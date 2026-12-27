import contextlib
import importlib.util
import io
import tempfile
import unittest
from pathlib import Path

CHECK_PY = Path(__file__).resolve().parent.parent / "development/emfatic/scripts/check-emfatic.py"
_spec = importlib.util.spec_from_file_location("check_emfatic", CHECK_PY)
check = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check)

HEADER = '@namespace(uri="http://example.org/shop", prefix="shop")\npackage shop;\n'

VALID = HEADER + '''
import "http://www.eclipse.org/emf/2002/Ecore";

@GenModel(documentation="A library.")
class Library {
  attr String[1] name;
  val Book[*]#library books;
  val Member[*] members;
  val StringToBook[*] index;
  op Book[?] findBook(String title) throws NotFound;
  op <T extends Book> T first(ecore.EEList<? extends T> list);
}

abstract class Item<K> extends Base : java.lang.Object {
  attr K key;
}

class Base {}

class Book extends Base {
  id attr String[1] ~id;
  attr String[1] title;
  attr int pages = -1;
  !unique attr String[*] tags;
  ref Library[1]#books library;
  readonly transient !resolve ref Member[0..4] readers;
  attr Genre genre;
  attr LocalDate published;
  @ExtendedMetaData(kind="element", name="isbn")
  attr Isbn isbn;
}

class Member {}
class NotFound {}

datatype LocalDate : java.time.LocalDate;
transient datatype Bytes : "byte[]";
@ExtendedMetaData(pattern="\\d{13}", whiteSpace="collapse")
datatype Isbn : java.lang.String;

enum Genre {
  FICTION;
  @GenModel(documentation="Non-fiction.") NON_FICTION = 3;
  POETRY;
}

mapentry StringToBook : String -> Book;

package sub {
  class Shelf {
    ref Book[*] books;
  }
}
'''


def run(text):
    return check.check_text(text)


def messages(text, severity=None):
    return [f.message for f in run(text) if severity is None or f.severity == severity]


class ValidModelTest(unittest.TestCase):
    def test_valid_model_has_no_findings(self):
        self.assertEqual(run(VALID), [])

    def test_comments_are_skipped(self):
        self.assertEqual(run(HEADER + "// line\n/* block\n comment */ class A {}\n"), [])

    def test_annotation_without_details(self):
        self.assertEqual(run(HEADER + "@AggregateRoot\n@Marker()\nclass A {}\n"), [])

    def test_namespace_on_sub_package(self):
        self.assertEqual(run(HEADER + '@namespace(uri="http://example.org/shop/sub", prefix="sub")\npackage sub {\n}\n'), [])

    def test_unicode_identifier(self):
        self.assertEqual(run(HEADER + "class Straße {\n  attr String größe;\n}\n"), [])

    def test_custom_annotation_accepts_any_key(self):
        text = '@EmfaticAnnotationMap(my="http://foo/bar")\n' + HEADER + \
               '@my(anything="x")\n@"http://other/uri"(k="v")\n@plain(k=v)\nclass A {}\n'
        self.assertEqual(run(text), [])


class SyntaxTest(unittest.TestCase):
    def assertSyntax(self, text, fragment, line=None):
        findings = run(text)
        self.assertEqual(len(findings), 1, findings)
        self.assertEqual(findings[0].severity, "error")
        self.assertIn(fragment, findings[0].message)
        if line is not None:
            self.assertEqual(findings[0].line, line)

    def test_keyword_as_attribute_name(self):
        self.assertSyntax(HEADER + "class A {\n  attr String id;\n}\n", "write '~id'", line=4)

    def test_keyword_in_qualified_name(self):
        text = HEADER + "datatype D : javax.xml.datatype.XMLGregorianCalendar;\n"
        self.assertSyntax(text, "write a Java class name in double quotes")
        self.assertEqual(run(HEADER + 'datatype D : "javax.xml.datatype.XMLGregorianCalendar";\n'), [])
        self.assertEqual(run(text.replace(".datatype.", ".~datatype.")), [])

    def test_keyword_as_package_name(self):
        self.assertSyntax("package op;\n", "write '~op'")

    def test_import_before_package(self):
        self.assertSyntax('import "x";\npackage p;\n', "before 'import'")

    def test_import_after_declaration(self):
        self.assertSyntax(HEADER + 'class A {}\nimport "x";\n', "directly after the package")

    def test_line_comment_at_end_of_file(self):
        self.assertSyntax(HEADER + "class A {}\n// end", "line break")

    def test_annotation_keyword_value(self):
        self.assertSyntax(HEADER + "class A {\n  @Ecore(invariant=true)\n  op boolean ok();\n}\n", '"true"')

    def test_annotation_number_value(self):
        self.assertSyntax(HEADER + "@ExtendedMetaData(maxLength=10)\ndatatype S : java.lang.String;\n", '"10"')

    def test_modifier_in_mapentry(self):
        self.assertSyntax(HEADER + "class Book {}\nmapentry M : String -> val Book;\n", "no modifiers")

    def test_modifier_after_feature_keyword(self):
        self.assertSyntax(HEADER + "class A {\n  attr !unique String[*] s;\n}\n", "modifiers before")

    def test_multiplicity_after_opposite(self):
        self.assertSyntax(HEADER + "class A {\n  ref A#back[*] fwd;\n}\n", "before '#'")

    def test_enum_literal_with_comma(self):
        self.assertSyntax(HEADER + "enum E {\n  A,\n  B;\n}\n", "not ','")

    def test_negative_enum_value(self):
        self.assertSyntax(HEADER + "enum E {\n  A = -1;\n}\n", "non-negative")

    def test_main_package_with_braces(self):
        self.assertSyntax("package p {\n}\n", "package name;")

    def test_operation_body(self):
        self.assertSyntax(HEADER + "class A {\n  op void f() {}\n}\n", "@GenModel(body")

    def test_datatype_array_without_quotes(self):
        self.assertSyntax(HEADER + "datatype B : byte[];\n", '"byte[]"')

    def test_unterminated_string(self):
        self.assertSyntax(HEADER + '@GenModel(documentation="x)\nclass A {}\n', "unterminated")

    def test_extends_after_instance_class(self):
        self.assertSyntax(HEADER + "class A {}\nclass B : java.lang.Object extends A {}\n", "before ': Instance")


class SemanticTest(unittest.TestCase):
    def test_interface_must_be_abstract(self):
        self.assertIn("abstract interface", messages(HEADER + "interface I {}\n", "error")[0])
        self.assertEqual(run(HEADER + "abstract interface I {}\n"), [])

    def test_identifier_without_id_modifier(self):
        found = messages(HEADER + "class A {\n  attr String[1] ~id;\n}\n", "warning")
        self.assertIn("'id' modifier", found[0])

    def test_optional_identifier(self):
        found = messages(HEADER + "class A {\n  id attr String code;\n}\n", "warning")
        self.assertIn("[1]", found[0])
        self.assertEqual(run(HEADER + "class A {\n  id attr String[1] code;\n}\n"), [])
        self.assertEqual(run(HEADER + "class A {\n  id !id attr String n;\n}\n"), [])

    def test_two_identifiers(self):
        text = HEADER + "class A {\n  id attr String[1] a;\n  id attr String[1] b;\n}\n"
        self.assertIn("more than one", messages(text, "warning")[0])

    def test_missing_namespace_is_warning(self):
        self.assertEqual(len(messages("package p;\nclass A {}\n", "warning")), 1)
        self.assertEqual(messages("package p;\nclass A {}\n", "error"), [])

    def test_type_qualified_with_own_package(self):
        found = messages(HEADER + "class A {\n  ref shop.B b;\n}\nclass B {}\n", "error")
        self.assertEqual(len(found), 1)
        self.assertIn("own package", found[0])

    def test_unknown_type_without_imports(self):
        self.assertIn("unknown type 'Missing'", messages(HEADER + "class A {\n  ref Missing m;\n}\n", "error")[0])

    def test_simple_name_never_resolves_through_import(self):
        found = messages(HEADER + 'import "other.ecore";\nclass A {\n  ref Missing m;\n}\n', "error")
        self.assertIn("name of its package", found[0])

    def test_qualified_type_from_import_is_not_reported(self):
        self.assertEqual(run(HEADER + 'import "other.ecore";\nclass A {\n  ref other.Missing m;\n}\n'), [])

    def test_bare_ecore_classifier_outside_basic_types(self):
        found = messages(HEADER + "class A {\n  ref EAttribute a;\n}\n", "error")
        self.assertIn("'ecore.EAttribute'", found[0])

    def test_attribute_of_class_type(self):
        self.assertIn("is a class", messages(HEADER + "class A {\n  attr B b;\n}\nclass B {}\n", "error")[0])

    def test_reference_of_data_type(self):
        self.assertIn("use 'attr'", messages(HEADER + "class A {\n  ref String s;\n}\n", "error")[0])

    def test_superclass_data_type(self):
        self.assertIn("superclass", messages(HEADER + "class A extends String {}\n", "error")[0])

    def test_unknown_ecore_classifier(self):
        self.assertIn("no classifier", messages(HEADER + "class A {\n  attr ecore.EStrin s;\n}\n", "error")[0])

    def test_type_from_sibling_sub_package(self):
        text = HEADER + "package a {\n  class X {}\n}\npackage b {\n  class Y {\n    ref X x;\n  }\n}\n"
        self.assertIn("write 'a.X'", messages(text, "error")[0])
        self.assertEqual(run(text.replace("ref X x", "ref a.X x")), [])

    def test_overloaded_operation(self):
        text = HEADER + "class A {\n  op void publish(int a);\n  op void publish(String b);\n}\n"
        found = run(text)
        self.assertEqual([(f.severity, f.line) for f in found], [("error", 5)])
        self.assertIn("overloaded", found[0].message)

    def test_duplicate_feature_classifier_and_literal(self):
        text = HEADER + "class A {\n  attr int x;\n  attr int x;\n}\nclass A {}\nenum E {\n  L;\n  L;\n}\n"
        self.assertEqual(len(messages(text, "error")), 3)

    def test_opposite_missing(self):
        text = HEADER + "class A {\n  ref B#nope b;\n}\nclass B {}\n"
        self.assertIn("has no reference 'nope'", messages(text, "error")[0])

    def test_opposite_on_one_end_only(self):
        text = HEADER + "class A {\n  ref B#a b;\n}\nclass B {\n  ref A a;\n}\n"
        self.assertIn("one end only", messages(text, "error")[0])

    def test_opposite_mismatch(self):
        text = HEADER + "class A {\n  ref B#a b;\n  ref B c;\n}\nclass B {\n  ref A#c a;\n}\n"
        self.assertTrue(any("names opposite" in m for m in messages(text, "error")))

    def test_opposite_both_containment(self):
        text = HEADER + "class A {\n  val B#a b;\n}\nclass B {\n  val A#b a;\n}\n"
        self.assertTrue(any("containments" in m for m in messages(text, "error")))

    def test_opposite_inherited(self):
        text = HEADER + "class A {\n  ref B#owner b;\n}\nclass Base {\n  ref A#b owner;\n}\nclass B extends Base {}\n"
        self.assertIn("make the reference type 'Base'", messages(text, "error")[0])
        self.assertEqual(run(text.replace("ref B#owner b", "ref Base#owner b")), [])

    def test_opposite_attribute(self):
        text = HEADER + "class A {\n  ref B#x b;\n}\nclass B {\n  attr int x;\n}\n"
        self.assertIn("ClassCastException", messages(text, "error")[0])

    def test_basic_type_before_enclosing_package(self):
        text = HEADER + "class String {\n}\npackage billing {\n  class Payment {\n    attr String note;\n  }\n}\n"
        self.assertEqual(run(text), [])
        own = HEADER + "class String {\n}\nclass Payment {\n  attr String note;\n}\n"
        self.assertIn("is a class", messages(own, "error")[0])

    def test_opposite_is_found_in_supertype_first(self):
        text = HEADER + "abstract class Entry {\n  ref Order order;\n}\nclass Line extends Entry {\n" \
                        "  attr String order;\n}\nclass Order {\n  val Line[*]#order lines;\n}\n"
        found = messages(text, "error")
        self.assertFalse(any("is an attribute" in m for m in found), found)
        swapped = HEADER + "abstract class Entry {\n  attr String order;\n}\nclass Line extends Entry {\n" \
                           "  ref Order#lines order;\n}\nclass Order {\n  val Line[*]#order lines;\n}\n"
        self.assertTrue(any("'order' is an attribute" in m for m in messages(swapped, "error")))

    def test_feature_name_clashes_with_inherited_feature(self):
        text = HEADER + "class Base {\n  attr int x;\n}\nclass Mid extends Base {}\n" \
                        "class Sub extends Mid, Base {\n  attr int x;\n  attr int y;\n}\n"
        found = run(text)
        self.assertEqual([(f.severity, f.line) for f in found], [("error", 8)])
        self.assertIn("inherited from 'Base'", found[0].message)

    def test_feature_name_clashes_between_supertypes(self):
        text = HEADER + "class A {\n  attr int x;\n}\nclass B {\n  attr int x;\n}\n" \
                        "class C extends A, B {}\nclass D extends C {}\n"
        found = run(text)
        self.assertEqual([(f.severity, f.line) for f in found], [("error", 9)])
        self.assertIn("inherits 'x' from both 'A' and 'B'", found[0].message)

    def test_diamond_inherits_one_feature(self):
        text = HEADER + "class Base {\n  attr int x;\n}\nclass L extends Base {}\nclass R extends Base {}\n" \
                        "class J extends L, R {}\n"
        self.assertEqual(run(text), [])

    def test_inherited_clash_is_reported_once(self):
        text = HEADER + "class A {\n  attr int x;\n}\nclass B extends A {\n  attr int x;\n}\nclass C extends B {}\n"
        self.assertEqual([f.line for f in run(text)], [7])


class AnnotationTest(unittest.TestCase):
    def test_unknown_genmodel_key_is_warning(self):
        found = run(HEADER + '@GenModel(documentaton="x")\nclass A {}\n')
        self.assertEqual([f.severity for f in found], ["warning"])
        self.assertIn("documentaton", found[0].message)

    def test_labels_are_case_insensitive(self):
        self.assertEqual(run(HEADER + '@genmodel(documentation="x")\n@ECORE(constraints="a b")\nclass A {}\n'), [])

    def test_full_uri_source_is_checked(self):
        found = run(HEADER + '@"http://www.eclipse.org/emf/2002/GenModel"(nope="x")\nclass A {}\n')
        self.assertEqual(len(found), 1)

    def test_genmodel_package_keys(self):
        text = '@GenModel(basePackage="org.example", modelDirectory="/m/src", prefix="Shop")\n' + HEADER
        self.assertEqual(run(text), [])

    def test_genmodel_keys_depend_on_element(self):
        text = HEADER + 'class A {\n  @GenModel(body="return 1;")\n  attr int x;\n  @GenModel(body="return 1;")\n' \
                        '  op int y();\n}\n'
        found = run(text)
        self.assertEqual([(f.severity, f.line) for f in found], [("warning", 4)])

    def test_facet_on_attribute_points_to_datatype(self):
        text = HEADER + 'class A {\n  @ExtendedMetaData(maxLength="10")\n  attr String s;\n}\n'
        self.assertIn("declare a datatype", messages(text, "warning")[0])

    def test_ecore_annotation_invalid_location(self):
        found = run(HEADER + 'class A {\n  @Ecore(constraints="x")\n  attr int x;\n}\n')
        self.assertIn("not valid on an attribute", found[0].message)

    def test_extended_metadata_enum_values(self):
        text = HEADER + 'class A {\n  @ExtendedMetaData(kind="elment")\n  attr int x;\n}\n'
        self.assertIn("takes one of", messages(text, "warning")[0])

    def test_ecore_invariant_value(self):
        text = HEADER + 'class A {\n  @Ecore(invariant="yes")\n  op boolean ok();\n}\n'
        self.assertIn("takes one of", messages(text, "warning")[0])

    def test_duplicate_builtin_annotation(self):
        text = HEADER + '@GenModel(documentation="a")\n@GenModel(documentation="b")\nclass A {}\n'
        self.assertIn("second @GenModel", messages(text, "warning")[0])

    def test_double_backslash_in_value(self):
        text = HEADER + '@ExtendedMetaData(pattern="\\\\d+")\ndatatype S : java.lang.String;\n'
        self.assertIn("does not unescape", messages(text, "warning")[0])

    def test_namespace_keys(self):
        self.assertEqual(len(run('@namespace(uri="u", prefix="p", nsuri="x")\npackage p;\n')), 1)

    def test_annotation_map_to_builtin_uri(self):
        text = '@EmfaticAnnotationMap(gm="http://www.eclipse.org/emf/2002/GenModel")\n' + HEADER + \
               '@gm(nope="x")\nclass A {}\n'
        self.assertEqual(len(messages(text, "warning")), 1)


class CliTest(unittest.TestCase):
    def run_main(self, files):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        for name, content in files.items():
            (root / name).write_text(content, encoding="utf-8")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = check.main([str(root)])
        return code, out.getvalue()

    def test_exit_zero_on_valid_directory(self):
        code, out = self.run_main({"a.emf": VALID})
        self.assertEqual(code, 0)
        self.assertIn("1 file(s), 0 error(s), 0 warning(s)", out)

    def test_exit_one_on_error_with_location(self):
        code, out = self.run_main({"bad.emf": HEADER + "class A {\n  attr String id;\n}\n"})
        self.assertEqual(code, 1)
        self.assertIn("bad.emf:4:15: error:", out)

    def test_exit_two_on_missing_path(self):
        err = io.StringIO()
        with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(check.main(["/no/such/path.emf"]), 2)


if __name__ == "__main__":
    unittest.main()
