#!/usr/bin/env python3
"""Check Emfatic (.emf) source files for syntax errors and for mistakes that compile without an error.

Usage: python3 check-emfatic.py <file.emf | directory> ...
Prints one line for each finding: <path>:<line>:<column>: <error|warning>: <message>.
Exit code 0 when no error, 1 when an error, 2 when a path cannot be read. Python 3 standard library only.

The parser follows the grammar of Eclipse Emfatic 1.1.0 (Emfatic2.jj), and the type resolution of its
Connector. The script does not write a .ecore file, and does not read imported models: it does not check a
type that is qualified with the name of an imported package.
"""
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional

KEYWORDS = {
    "package", "import", "abstract", "class", "interface", "extends", "super", "attr", "ref", "val", "op",
    "throws", "void", "true", "false", "datatype", "enum", "mapentry", "transient", "readonly", "volatile",
    "unsettable", "derived", "unique", "ordered", "resolve", "id",
}
MODIFIERS = {"readonly", "volatile", "transient", "unsettable", "derived", "unique", "ordered", "resolve", "id"}

# Names that resolve without a package (EmfaticBasicTypes). All are data types, except EObject and EClass.
BASIC_TYPES = {
    "boolean", "Boolean", "byte", "Byte", "char", "Character", "double", "Double", "float", "Float", "int",
    "Integer", "long", "Long", "short", "Short", "Date", "String", "Object", "Class", "EObject", "EClass",
    "EBoolean", "EByte", "EChar", "EDouble", "EFloat", "EInt", "ELong", "EShort", "EBooleanObject",
    "EByteObject", "ECharacterObject", "EDoubleObject", "EFloatObject", "EIntegerObject", "ELongObject",
    "EShortObject", "EDate", "EString", "EJavaClass", "EBigInteger", "EBigDecimal", "EResource", "EResourceSet",
    "EEnumerator", "EEList", "ETreeIterator", "EJavaObject",
}
ECORE_CLASSES = {
    "EAnnotation", "EAttribute", "EClass", "EClassifier", "EDataType", "EEnum", "EEnumLiteral", "EFactory",
    "EGenericType", "EModelElement", "ENamedElement", "EObject", "EOperation", "EPackage", "EParameter",
    "EReference", "EStringToStringMapEntry", "EStructuralFeature", "ETypedElement", "ETypeParameter",
}
# Classifiers of the Ecore package, which every file imports as "ecore".
ECORE_CLASSIFIERS = ECORE_CLASSES | {
    "EBigDecimal", "EBigInteger", "EBoolean", "EBooleanObject", "EByte", "EByteArray", "EByteObject", "EChar",
    "ECharacterObject", "EDate", "EDiagnosticChain", "EDouble", "EDoubleObject", "EEList", "EEnumerator",
    "EFeatureMap", "EFeatureMapEntry", "EFloat", "EFloatObject", "EInt", "EIntegerObject",
    "EInvocationTargetException", "EJavaClass", "EJavaObject", "ELong", "ELongObject", "EMap", "EResource",
    "EResourceSet", "EShort", "EShortObject", "EString", "ETreeIterator",
}

ECORE_URI = "http://www.eclipse.org/emf/2002/Ecore"
GENMODEL_URI = "http://www.eclipse.org/emf/2002/GenModel"
EXTENDED_URI = "http:///org/eclipse/emf/ecore/util/ExtendedMetaData"
MAP_URI = "http://www.eclipse.org/emf/2004/EmfaticAnnotationMap"
BUILTIN_LABELS = {"ecore": ECORE_URI, "genmodel": GENMODEL_URI, "extendedmetadata": EXTENDED_URI,
                  "emfaticannotationmap": MAP_URI}
LABEL_NAMES = {ECORE_URI: "Ecore", GENMODEL_URI: "GenModel", EXTENDED_URI: "ExtendedMetaData"}

# Detail keys for each element kind. Sources: EcoreAnnotation.ecore, ExtendedMetaData.ecore, and the
# EAttributes of the GenModel classes (GenModel.ecore) that GenModelAnnotatonValidator accepts.
# A kind that is not in a table is an invalid location for the annotation.
_GEN_TYPED = {"documentation"}
_GEN_FEATURE = _GEN_TYPED | {
    "property", "notify", "children", "createChild", "propertyCategory", "propertyFilterFlags",
    "propertyDescription", "propertyMultiLine", "propertySortChoices", "suppressedGetVisibility",
    "suppressedSetVisibility", "suppressedIsSetVisibility", "suppressedUnsetVisibility", "get",
    "propertyEditorFactory",
}
_GEN_PACKAGE = {
    "prefix", "basePackage", "resource", "disposableProviderFactory", "adapterFactory", "loadInitialization",
    "interfacePackageSuffix", "metaDataPackageSuffix", "classPackageSuffix", "utilityPackageSuffix",
    "providerPackageSuffix", "presentationPackageSuffix", "testsPackageSuffix", "generateExampleClass",
    "literalsInterface", "dataTypeConverters", "multipleEditorPages", "generateModelWizard",
    "extensibleProviderFactory", "childCreationExtenders", "contentTypeIdentifier", "fileExtensions",
    "publicationLocation", "documentation", "loadInitializationFileExtension", "familyTreeInitialization",
}
_GEN_MODEL = {
    "copyrightText", "modelDirectory", "creationCommands", "creationIcons", "creationSubmenus", "editDirectory",
    "editorDirectory", "modelPluginID", "templateDirectory", "runtimeJar", "foreignModel", "dynamicTemplates",
    "redirection", "forceOverwrite", "nonExternalizedStringTag", "modelName", "modelPluginClass",
    "editPluginClass", "editorPluginClass", "updateClasspath", "generateSchema", "nonNLSMarkers",
    "staticPackages", "modelPluginVariables", "rootExtendsInterface", "rootExtendsClass",
    "rootImplementsInterface", "suppressEMFTypes", "suppressEMFMetaData", "suppressEMFModelTags",
    "suppressInterfaces", "featureMapWrapperInterface", "featureMapWrapperInternalInterface",
    "featureMapWrapperClass", "runtimeCompatibility", "richClientPlatform", "reflectiveDelegation",
    "codeFormatting", "commentFormatting", "testsDirectory", "testSuiteClass", "booleanFlagsField",
    "booleanFlagsReservedBits", "importerID", "bundleManifest", "featureDelegation", "containmentProxies",
    "minimalReflectiveMethods", "suppressContainment", "suppressNotification", "arrayAccessors",
    "suppressUnsettable", "facadeHelperClass", "complianceLevel", "suppressGenModelAnnotations",
    "copyrightFields", "binaryCompatibleReflectiveMethods", "publicConstructors", "templatePluginVariables",
    "providerRootExtendsClass", "editPluginID", "editPluginVariables", "editorPluginID",
    "editorPluginVariables", "testsPluginID", "testsPluginVariables", "optimizedHasChildren", "tableProviders",
    "colorProviders", "fontProviders", "runtimeVersion", "language", "packedEnums", "interfaceNamePattern",
    "classNamePattern", "operationReflection", "richAjaxPlatform", "runtimePlatform", "importOrganizing",
    "pluginKey", "decoration", "styleProviders", "cleanup", "oSGiCompatible", "eclipsePlatformVersion",
    "modelDocumentation", "autoResizeProperties", "autoExpandProperties", "findAction", "expandAllAction",
    "collapseAllAction", "revertAction", "codeStyle", "oSGiStyle",
}
_GEN_DATATYPE = {"documentation", "create", "convert", "propertyEditorFactory"}
_EMD_DATATYPE = {
    "name", "baseType", "itemType", "memberTypes", "whiteSpace", "enumeration", "pattern", "totalDigits",
    "fractionDigits", "length", "minLength", "maxLength", "minExclusive", "maxExclusive", "minInclusive",
    "maxInclusive",
}
ANNOTATION_KEYS = {
    ECORE_URI: {
        "package": {"schemaLocation", "settingDelegates", "validationDelegates", "invocationDelegates",
                    "conversionDelegates", "queryDelegates"},
        "class": {"constraints"}, "datatype": {"constraints"}, "enum": {"constraints"},
        "operation": {"invariant"},
    },
    GENMODEL_URI: {
        "package": _GEN_PACKAGE | _GEN_MODEL,
        "class": {"documentation", "provider", "image", "dynamic", "labelFeature"},
        "datatype": _GEN_DATATYPE, "enum": _GEN_DATATYPE | {"typeSafeEnumCompatible"},
        "literal": {"documentation"}, "attribute": _GEN_FEATURE, "reference": _GEN_FEATURE,
        "operation": _GEN_TYPED | {"suppressedVisibility", "body"}, "parameter": _GEN_TYPED,
    },
    EXTENDED_URI: {
        "package": {"qualified"}, "class": {"name", "kind"}, "datatype": _EMD_DATATYPE, "enum": {"name"},
        "attribute": {"name", "namespace", "kind", "wildcards", "processing", "group", "affiliation"},
        "reference": {"name", "namespace", "kind", "wildcards", "processing", "group", "affiliation"},
    },
}
# Allowed values of enum-typed detail keys: (source, element kind, key) -> values.
ANNOTATION_VALUES = {
    (ECORE_URI, "operation", "invariant"): {"true", "false"},
    (EXTENDED_URI, "class", "kind"): {"empty", "simple", "mixed", "elementOnly"},
    (EXTENDED_URI, "attribute", "kind"): {"simple", "attribute", "attributeWildcard", "element",
                                          "elementWildcard", "group"},
    (EXTENDED_URI, "reference", "kind"): {"simple", "attribute", "element"},
    (EXTENDED_URI, "attribute", "processing"): {"strict", "lax", "skip"},
    (EXTENDED_URI, "reference", "processing"): {"strict", "lax", "skip"},
    (EXTENDED_URI, "datatype", "whiteSpace"): {"preserve", "replace", "collapse"},
}

# Letters of an identifier (Emfatic2.jj, LETTERORUNDERSCORE).
LETTER = "A-Za-z_\u00c0-\u00d6\u00d8-\u00f6\u00f8-\u1fff\u3040-\u318f\u3300-\u337f\u3400-\u3d2d\u4e00-\u9fff\uf900-\ufaff"
TOKEN = re.compile(r"""
    (?P<ws>[ \t\f\r\n]+)
  | (?P<comment>//[^\r\n]*\r?\n|/\*.*?\*/)
  | (?P<id>~?[LETTER][LETTER0-9]*)
  | (?P<string>"(?:\\(?:[tfrn"'\\]|[0-9]{3})|[^"])*")
  | (?P<char>'(?:\\(?:[tfrn"'\\]|[0-9]{3})|[^'])')
  | (?P<int>[0-9]+)
  | (?P<punct>\.\.|->|[@(),=;.$:{}<>&?\[\]*+#!-])
""".replace("LETTER", LETTER), re.VERBOSE | re.DOTALL)


@dataclass
class Token:
    kind: str  # "ident", "string", "char", "int", "eof", a keyword, or a punctuation string
    text: str  # identifier without "~", string without quotes, or the literal text
    line: int
    col: int
    escaped: bool = False


@dataclass
class Finding:
    severity: str
    line: int
    col: int
    message: str


class EmfaticSyntaxError(Exception):
    def __init__(self, tok: Token, message: str):
        super().__init__(message)
        self.tok = tok
        self.message = message


@dataclass
class TypeRef:
    name: str  # qualified name as written, or "?" for a wildcard
    tok: Token
    args: List["TypeRef"] = field(default_factory=list)
    lower: int = 0  # lower bound of the multiplicity


@dataclass
class Annotation:
    source: str
    details: list  # (key, value, key token, value token)
    tok: Token


@dataclass
class Feature:
    kind: str  # "attr", "ref", "val"
    type: TypeRef
    name: str
    tok: Token
    annotations: list
    opposite: Optional[str] = None
    opposite_tok: Optional[Token] = None
    is_id: bool = False


@dataclass
class Param:
    name: str
    type: TypeRef
    tok: Token
    annotations: list


@dataclass
class Operation:
    name: str
    result: Optional[TypeRef]
    params: List[Param]
    throws: List[TypeRef]
    type_params: list
    tok: Token
    annotations: list


@dataclass
class Classifier:
    kind: str  # "class", "datatype", "enum", "mapentry"
    name: str
    tok: Token
    annotations: list
    type_params: list = field(default_factory=list)  # (name, bounds)
    supers: List[TypeRef] = field(default_factory=list)
    features: List[Feature] = field(default_factory=list)
    operations: List[Operation] = field(default_factory=list)
    literals: list = field(default_factory=list)  # (name, token, annotations)
    map_types: List[TypeRef] = field(default_factory=list)
    plain_interface: bool = False  # "interface" without "abstract"


@dataclass
class Package:
    name: str
    tok: Token
    annotations: list
    parent: Optional["Package"] = None
    classifiers: List[Classifier] = field(default_factory=list)
    packages: List["Package"] = field(default_factory=list)


def tokenize(text: str) -> List[Token]:
    tokens, pos, line, line_start = [], 0, 1, 0
    while pos < len(text):
        m = TOKEN.match(text, pos)
        col = pos - line_start + 1
        if not m:
            bad = Token("?", text[pos], line, col)
            if text[pos] in "\"'":
                raise EmfaticSyntaxError(bad, "unterminated string or character literal")
            if text.startswith("/*", pos):
                raise EmfaticSyntaxError(bad, "unterminated comment")
            if text.startswith("//", pos):
                raise EmfaticSyntaxError(bad, "a '//' comment needs a line break after it: Emfatic rejects a "
                                              "comment on the last line without a newline")
            raise EmfaticSyntaxError(bad, f"unexpected character '{text[pos]}'")
        kind, value = m.lastgroup, m.group()
        if kind == "id":
            if value.startswith("~"):
                tokens.append(Token("ident", value[1:], line, col, escaped=True))
            else:
                tokens.append(Token(value if value in KEYWORDS else "ident", value, line, col))
        elif kind == "string":
            tokens.append(Token("string", value[1:-1], line, col))
        elif kind in ("char", "int"):
            tokens.append(Token(kind, value, line, col))
        elif kind == "punct":
            tokens.append(Token(value, value, line, col))
        newlines = value.count("\n")
        if newlines:
            line += newlines
            line_start = m.start() + value.rindex("\n") + 1
        pos = m.end()
    tokens.append(Token("eof", "end of file", line, pos - line_start + 1))
    return tokens


class Parser:
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.pos = 0
        self.imports = []  # (alias, uri, token)

    def peek(self, offset: int = 0) -> Token:
        return self.tokens[min(self.pos + offset, len(self.tokens) - 1)]

    def at(self, *kinds: str) -> bool:
        return self.peek().kind in kinds

    def next(self) -> Token:
        tok = self.peek()
        self.pos += 1
        return tok

    def fail(self, expected: str, hint: str = ""):
        tok = self.peek()
        found = "end of file" if tok.kind == "eof" else f"'{tok.text}'"
        if not hint and tok.kind in KEYWORDS and "name" in expected:
            hint = f"'{tok.text}' is a keyword: write '~{tok.text}' to use it as a name"
        raise EmfaticSyntaxError(tok, f"expected {expected}, found {found}" + (f"; {hint}" if hint else ""))

    def expect(self, kind: str, expected: str = "", hint: str = "") -> Token:
        if not self.at(kind):
            self.fail(expected or f"'{kind}'", hint)
        return self.next()

    def name(self, what: str = "a name") -> Token:
        return self.expect("ident", what)

    def qualified_id(self, what: str = "a name") -> str:
        text = self.name(what).text
        while self.at(".", "$"):
            text += self.next().text
            if self.peek().kind in KEYWORDS:
                kw = self.peek().text
                self.fail(what, f"'{kw}' is a keyword, also inside a qualified name: write a Java class "
                                f"name in double quotes, or write '{text}~{kw}...'")
            text += self.name(what).text
        return text

    def string_or_qid(self, what: str, hint: str = "") -> Token:
        if self.at("string"):
            return self.next()
        if not self.at("ident"):
            self.fail(what, hint)
        tok = self.peek()
        return Token("ident", self.qualified_id(what), tok.line, tok.col)

    # Grammar: compUnit : packageDecl importStmts topLevelDecls
    def compilation_unit(self) -> Package:
        annotations = self.annotations()
        if self.at("import"):
            self.fail("'package'", "the package declaration must come before 'import'")
        tok = self.expect("package", "'package'")
        name = self.qualified_id("the package name")
        self.expect(";", "';' after the package name",
                    "the main package ends with ';': write 'package name;', not 'package name { ... }'"
                    if self.at("{") else "")
        root = Package(name, tok, annotations)
        while self.at("import"):
            itok = self.next()
            alias = None
            if self.at("ident") and self.peek(1).kind == "=":
                alias = self.next().text
                self.next()
            uri = self.string_or_qid("an import URI in double quotes")
            self.expect(";", "';' after the import")
            self.imports.append((alias, uri.text, itok))
        self.top_level_decls(root, top=True)
        if not self.at("eof"):
            self.fail("a declaration",
                      "'import' must come directly after the package declaration" if self.at("import") else "")
        return root

    def top_level_decls(self, pkg: Package, top: bool = False):
        while True:
            if not top and self.at("}"):
                return
            if self.at("eof", "import") or (top and self.at("}")):
                return
            annotations = self.annotations()
            if self.at("package"):
                tok = self.next()
                sub = Package(self.name("a sub-package name").text, tok, annotations, parent=pkg)
                self.expect("{", "'{'")
                self.top_level_decls(sub)
                self.expect("}", "'}' to close the sub-package")
                pkg.packages.append(sub)
            elif self.at("abstract", "class", "interface"):
                pkg.classifiers.append(self.class_decl(annotations))
            elif self.at("transient", "datatype"):
                pkg.classifiers.append(self.datatype_decl(annotations))
            elif self.at("enum"):
                pkg.classifiers.append(self.enum_decl(annotations))
            elif self.at("mapentry"):
                pkg.classifiers.append(self.mapentry_decl(annotations))
            else:
                self.fail("'class', 'interface', 'datatype', 'enum', 'mapentry', or 'package'",
                          "'import' must come directly after the package declaration" if self.at("import") else "")

    def annotations(self) -> List[Annotation]:
        result = []
        while self.at("@"):
            tok = self.next()
            source = self.string_or_qid("an annotation source")
            details = []
            if self.at("("):
                self.next()
                if not self.at(")"):
                    details.append(self.key_value())
                    while self.at(","):
                        self.next()
                        details.append(self.key_value())
                self.expect(")", "')' or ','")
            result.append(Annotation(source.text, details, tok))
        return result

    def key_value(self):
        hint = "write a key or value that is a number or a keyword in double quotes, for example \"10\" or \"true\""
        key = self.string_or_qid("an annotation key", hint)
        self.expect("=", "'=' after the annotation key")
        value = self.string_or_qid("an annotation value", hint)
        return key.text, value.text, key, value

    def type_params(self) -> list:
        params = []
        if not self.at("<"):
            return params
        self.next()
        while True:
            name = self.name("a type parameter name").text
            bounds = []
            if self.at("extends"):
                self.next()
                bounds.append(self.bound())
                while self.at("&"):
                    self.next()
                    bounds.append(self.bound())
            params.append((name, bounds))
            if not self.at(","):
                break
            self.next()
        self.expect(">", "'>' or ','")
        return params

    def bound(self) -> TypeRef:
        tok = self.peek()
        if tok.kind == "!" or tok.kind in MODIFIERS:
            self.fail("a type name", "write modifiers before 'attr', 'ref', 'val', or 'op'")
        ref = TypeRef(self.qualified_id("a type name"), tok)
        if self.at("<"):
            self.next()
            ref.args.append(self.type_arg())
            while self.at(","):
                self.next()
                ref.args.append(self.type_arg())
            self.expect(">", "'>' or ','")
        return ref

    def type_arg(self) -> TypeRef:
        if self.at("?"):
            tok = self.next()
            ref = TypeRef("?", tok)
            if self.at("extends", "super"):
                self.next()
                ref.args.append(self.bound())
            return ref
        return self.bound()

    def type_with_multiplicity(self) -> TypeRef:
        ref = self.bound()
        if self.at("["):
            self.next()
            if not self.at("]"):
                first = self.peek()
                self.multiplicity_bound()
                if first.kind == "int":
                    ref.lower = int(first.text)
                elif first.kind == "+":
                    ref.lower = 1
                if self.at(".."):
                    self.next()
                    self.multiplicity_bound()
            self.expect("]", "']'", "a multiplicity is [n], [m..n], [*], [+], [?], or [m..*]")
        return ref

    def multiplicity_bound(self):
        if not self.at("*", "+", "?", "int"):
            self.fail("a multiplicity bound", "a multiplicity is [n], [m..n], [*], [+], [?], or [m..*]")
        self.next()

    def class_decl(self, annotations) -> Classifier:
        abstract = self.at("abstract")
        if abstract:
            self.next()
        interface = self.next().kind == "interface"
        tok = self.name("a class name")
        c = Classifier("class", tok.text, tok, annotations)
        c.plain_interface = interface and not abstract
        c.type_params = self.type_params()
        if self.at("extends"):
            self.next()
            c.supers.append(self.bound())
            while self.at(","):
                self.next()
                c.supers.append(self.bound())
        if self.at(":"):
            self.next()
            self.bound()
        self.expect("{", "'{'", "write 'extends A, B' before ': InstanceClass'" if self.at("extends") else "")
        while not self.at("}"):
            if self.at("eof"):
                self.fail("'}' to close the class")
            self.member(c)
        self.next()
        return c

    def modifiers(self) -> set:
        """Parse modifiers. Return the modifiers that are set to true."""
        active = set()
        while self.at("!") or self.peek().kind in MODIFIERS:
            negated = self.at("!")
            if negated:
                self.next()
                if self.peek().kind not in MODIFIERS:
                    self.fail("a modifier after '!'")
            modifier = self.next().kind
            if negated:
                active.discard(modifier)
            else:
                active.add(modifier)
        return active

    def member(self, c: Classifier):
        annotations = self.annotations()
        modifiers = self.modifiers()
        if self.at("attr"):
            self.next()
            ref = self.type_with_multiplicity()
            tok = self.name("an attribute name")
            if self.at("="):
                self.next()
                if self.at("-"):
                    self.next()
                    self.expect("int", "an integer after '-'")
                elif self.at("true", "false", "int", "string", "char"):
                    self.next()
                else:
                    self.fail("a default value: true, false, an integer, a string, or a character")
            self.expect(";", "';'")
            c.features.append(Feature("attr", ref, tok.text, tok, annotations, is_id="id" in modifiers))
        elif self.at("ref", "val"):
            kind = self.next().kind
            ref = self.type_with_multiplicity()
            opposite = opposite_tok = None
            if self.at("#"):
                self.next()
                opposite_tok = self.name("the name of the opposite reference")
                opposite = opposite_tok.text
                if self.at("["):
                    self.fail("a reference name", "write the multiplicity before '#': Type[*]#opposite name")
            tok = self.name("a reference name")
            self.expect(";", "';'", "a reference takes no default value" if self.at("=") else "")
            c.features.append(Feature(kind, ref, tok.text, tok, annotations, opposite, opposite_tok))
        elif self.at("op"):
            self.next()
            type_params = self.type_params()
            result = None
            if self.at("void"):
                self.next()
            else:
                result = self.type_with_multiplicity()
            tok = self.name("an operation name")
            self.expect("(", "'('")
            params = []
            if not self.at(")"):
                params.append(self.param())
                while self.at(","):
                    self.next()
                    params.append(self.param())
            self.expect(")", "')' or ','")
            throws = []
            if self.at("throws"):
                self.next()
                throws.append(self.bound())
                while self.at(","):
                    self.next()
                    throws.append(self.bound())
            self.expect(";", "';'", "an operation has no body in Emfatic; put the body in "
                                    "@GenModel(body=\"...\")" if self.at("{") else "")
            c.operations.append(Operation(tok.text, result, params, throws, type_params, tok, annotations))
        else:
            self.fail("'attr', 'ref', 'val', or 'op'")

    def param(self) -> Param:
        annotations = self.annotations()
        self.modifiers()
        ref = self.type_with_multiplicity()
        tok = self.name("a parameter name")
        annotations += self.annotations()
        return Param(tok.text, ref, tok, annotations)

    def datatype_decl(self, annotations) -> Classifier:
        if self.at("transient"):
            self.next()
        self.expect("datatype")
        tok = self.name("a datatype name")
        self.expect(":", "':' and the Java instance class", "a datatype needs an instance class: "
                    "datatype Name : java.lang.Type;")
        self.string_or_qid("a Java class name, or a string such as \"byte[]\"")
        self.expect(";", "';'", "write an instance class with '[' or '<' in double quotes, for example "
                    "\"byte[]\"" if self.at("[", "<") else "")
        return Classifier("datatype", tok.text, tok, annotations)

    def enum_decl(self, annotations) -> Classifier:
        self.next()
        tok = self.name("an enum name")
        c = Classifier("enum", tok.text, tok, annotations)
        self.expect("{", "'{'")
        while not self.at("}"):
            lead = self.annotations()
            ltok = self.name("an enum literal name")
            if self.at("="):
                self.next()
                self.expect("int", "a non-negative integer value")
            trail = self.annotations()
            self.expect(";", "';' after the enum literal",
                        "end each enum literal with ';', not ','" if self.at(",") else "")
            c.literals.append((ltok.text, ltok, lead + trail))
        self.next()
        return c

    def mapentry_decl(self, annotations) -> Classifier:
        self.next()
        tok = self.name("a map entry name")
        c = Classifier("mapentry", tok.text, tok, annotations)
        hint = "a mapentry takes no modifiers and no 'attr', 'ref', or 'val': mapentry Name : Key -> Value;"
        self.expect(":", "':'")
        if self.at("attr", "ref", "val", "!") or self.peek().kind in MODIFIERS:
            self.fail("the key type", hint)
        c.map_types.append(self.type_with_multiplicity())
        self.expect("->", "'->'")
        if self.at("attr", "ref", "val", "!") or self.peek().kind in MODIFIERS:
            self.fail("the value type", hint)
        c.map_types.append(self.type_with_multiplicity())
        self.expect(";", "';'")
        return c


class Checker:
    def __init__(self, root: Package, imports: list):
        self.root = root
        self.imports = imports
        self.findings: List[Finding] = []
        self.labels = dict(BUILTIN_LABELS)
        self.package_of = {id(c): p for p in self.packages(root) for c in p.classifiers}

    def add(self, severity: str, tok: Token, message: str):
        self.findings.append(Finding(severity, tok.line, tok.col, message))

    def packages(self, pkg: Package):
        yield pkg
        for sub in pkg.packages:
            yield from self.packages(sub)

    def run(self) -> List[Finding]:
        for pkg in self.packages(self.root):
            for _, annotations in self.annotated(pkg):
                for a in annotations:
                    if a.source.lower() == "emfaticannotationmap" or a.source == MAP_URI:
                        for key, value, _, _ in a.details:
                            self.labels[key.lower()] = value
        if not any(a.source.lower() == "namespace" for a in self.root.annotations):
            self.add("warning", self.root.tok, "the main package has no @namespace(uri=\"...\", prefix=\"...\"); "
                                               "write it before 'package'")
        for pkg in self.packages(self.root):
            self.check_package(pkg)
            for kind, annotations in self.annotated(pkg):
                self.check_annotations(kind, annotations)
        return self.findings

    def annotated(self, pkg: Package):
        yield "package", pkg.annotations
        for c in pkg.classifiers:
            yield ("class" if c.kind == "mapentry" else c.kind), c.annotations
            for _, _, annotations in c.literals:
                yield "literal", annotations
            for f in c.features:
                yield ("attribute" if f.kind == "attr" else "reference"), f.annotations
            for op in c.operations:
                yield "operation", op.annotations
                for p in op.params:
                    yield "parameter", p.annotations

    def check_package(self, pkg: Package):
        self.duplicates([(c.name, c.tok) for c in pkg.classifiers] + [(p.name, p.tok) for p in pkg.packages],
                        "the package already declares '{}'")
        for c in pkg.classifiers:
            if c.plain_interface:
                self.add("error", c.tok, f"EMF requires an interface to be abstract: write 'abstract interface "
                                         f"{c.name}'")
            scope = {name for name, _ in c.type_params}
            self.duplicates([(name, c.tok) for name, _ in c.type_params], f"class '{c.name}' repeats type "
                                                                          f"parameter '{{}}'")
            for _, bounds in c.type_params:
                for b in bounds:
                    self.resolve(b, pkg, scope)
            for s in c.supers:
                if self.resolve(s, pkg, scope) == "datatype":
                    self.add("error", s.tok, f"superclass '{s.name}' is a data type; a superclass must be a class")
            for t in c.map_types:
                self.resolve(t, pkg, scope)
            self.duplicates([(f.name, f.tok) for f in c.features], f"class '{c.name}' already declares '{{}}'")
            self.check_inherited_names(c, pkg)
            self.check_identifiers(c)
            self.duplicates([(name, tok) for name, tok, _ in c.literals], f"enum '{c.name}' already declares '{{}}'")
            seen = set()
            for op in c.operations:
                if op.name in seen:
                    self.add("error", op.tok, f"operation '{op.name}' is overloaded: Emfatic leaves the parameter "
                                              f"types of the second declaration empty; give each operation a "
                                              f"distinct name")
                seen.add(op.name)
            for f in c.features:
                kind = self.resolve(f.type, pkg, scope)
                if f.kind == "attr" and kind == "class":
                    self.add("error", f.type.tok, f"attribute type '{f.type.name}' is a class; use 'val' "
                                                  f"(containment) or 'ref' for a class, 'attr' for a data type or enum")
                elif f.kind != "attr" and kind == "datatype":
                    self.add("error", f.type.tok, f"reference type '{f.type.name}' is a data type or enum; use "
                                                  f"'attr'")
                if f.opposite:
                    self.check_opposite(f, pkg)
            for op in c.operations:
                op_scope = scope | {name for name, _ in op.type_params}
                for ref in ([op.result] if op.result else []) + [p.type for p in op.params] + op.throws:
                    self.resolve(ref, pkg, op_scope)

    def check_inherited_names(self, c: Classifier, pkg: Package):
        """Report a feature name that is not unique in eAllStructuralFeatures, once: in the class where it starts."""
        inherited = {}  # name -> [(owner, feature)]
        for owner, g in self.all_features(c):
            if owner is not c:
                inherited.setdefault(g.name, []).append((owner, g))
        for f in c.features:
            if f.name in inherited:
                self.add("error", f.tok, f"feature '{f.name}' clashes with '{f.name}' inherited from "
                                         f"'{inherited[f.name][0][0].name}': EMF requires feature names to be "
                                         f"unique, also against inherited features")
        # A clash that a direct supertype already has is reported there.
        supers = [self.lookup(s.name, pkg) for s in c.supers]
        known = [{id(g) for _, g in self.all_features(s)} for s in supers if s is not None and s.kind == "class"]
        for name, found in inherited.items():
            first_owner, first = found[0]
            other = next((o for o, g in found[1:] if not any(id(first) in k and id(g) in k for k in known)), None)
            if other is not None:
                self.add("error", c.tok, f"class '{c.name}' inherits '{name}' from both '{first_owner.name}' and "
                                         f"'{other.name}': EMF requires feature names to be unique, also against "
                                         f"inherited features")

    def check_identifiers(self, c: Classifier):
        ids = [f for f in c.features if f.is_id]
        for f in c.features:
            if f.kind == "attr" and f.name == "id" and not f.is_id:
                self.add("warning", f.tok, "mark the identifier with the 'id' modifier: 'id attr ... ~id;'")
        for f in ids:
            if f.type.lower < 1:
                self.add("warning", f.type.tok, f"identifier '{f.name}' is optional: write the multiplicity [1]")
        for f in ids[1:]:
            self.add("warning", f.tok, f"class '{c.name}' has more than one 'id' attribute; EMF uses only the "
                                       f"first, '{ids[0].name}'")

    def duplicates(self, named, template: str):
        seen = set()
        for name, tok in named:
            if name in seen:
                self.add("error", tok, template.format(name))
            seen.add(name)

    def find_classifier(self, name: str, pkg: Package) -> Optional[Classifier]:
        """Find a local classifier the way Emfatic does: from pkg outwards, through sub-package names."""
        segments = name.split(".")
        scope = pkg
        while scope:
            target = scope
            for seg in segments[:-1]:
                target = next((p for p in target.packages if p.name == seg), None)
                if target is None:
                    break
            if target is not None:
                found = next((c for c in target.classifiers if c.name == segments[-1]), None)
                if found:
                    return found
            scope = scope.parent
        return None

    def lookup(self, name: str, pkg: Package) -> Optional[Classifier]:
        """Find the local classifier of a type name. A simple name finds a classifier of pkg, then a basic type,
        and only then a classifier of an enclosing package. Return None for a basic type."""
        if "." not in name:
            own = next((c for c in pkg.classifiers if c.name == name), None)
            if own is not None or name in BASIC_TYPES:
                return own
        return self.find_classifier(name, pkg)

    def resolve(self, ref: TypeRef, pkg: Package, type_params: set) -> Optional[str]:
        """Report a type that Emfatic cannot resolve. Return "class", "datatype", or None when not known."""
        for arg in ref.args:
            self.resolve(arg, pkg, type_params)
        name = ref.name
        if name == "?" or "$" in name or name in type_params:
            return None
        local = self.lookup(name, pkg)
        if local is not None:
            return "datatype" if local.kind in ("datatype", "enum") else "class"
        if "." not in name:
            if name in BASIC_TYPES:
                return "class" if name in ("EObject", "EClass") else "datatype"
            elsewhere = [p for p in self.packages(self.root) if any(c.name == name for c in p.classifiers)]
            if elsewhere:
                hint = f"it is declared in sub-package '{self.path(elsewhere[0])}': write '{self.path(elsewhere[0])}.{name}'"
            elif name in ECORE_CLASSIFIERS:
                hint = f"write 'ecore.{name}'"
            elif self.imports:
                hint = f"qualify a type from an imported model with the name of its package: 'pkg.{name}'"
            else:
                hint = "declare it, or check the spelling"
            self.add("error", ref.tok, f"unknown type '{name}': {hint}")
            return None
        first, rest = name.split(".", 1)
        own = self.root.name
        if name.startswith(own + "."):
            self.add("error", ref.tok, f"type '{name}' is qualified with the file's own package '{own}': Emfatic "
                                       f"cannot resolve it; write '{name[len(own) + 1:]}'")
            return None
        if first == "ecore":
            if rest not in ECORE_CLASSIFIERS:
                self.add("error", ref.tok, f"Ecore has no classifier '{rest}'")
                return None
            return "class" if rest in ECORE_CLASSES else "datatype"
        if any(p.name == first for p in self.packages(self.root) if p is not self.root):
            self.add("error", ref.tok, f"unknown type '{name}'")
        elif not self.imports:
            self.add("error", ref.tok, f"unknown type '{name}': no import declares package '{first}'")
        return None

    def path(self, pkg: Package) -> str:
        names = []
        while pkg is not None and pkg is not self.root:
            names.append(pkg.name)
            pkg = pkg.parent
        return ".".join(reversed(names))

    def check_opposite(self, f: Feature, pkg: Package):
        if f.type.name == "?" or "$" in f.type.name:
            return
        target = self.lookup(f.type.name, pkg)
        if target is None or target.kind != "class":
            return
        # Emfatic calls EClass.getEStructuralFeature: the first feature with the name in eAllStructuralFeatures.
        owner, other = next(((o, g) for o, g in self.all_features(target) if g.name == f.opposite), (None, None))
        if other is None:
            self.add("error", f.opposite_tok, f"'{target.name}' has no reference '{f.opposite}': Emfatic sets "
                                              f"no opposite, without an error")
        elif other.kind == "attr":
            self.add("error", f.opposite_tok, f"opposite '{f.opposite}' is an attribute: Emfatic fails with a "
                                              f"ClassCastException; an opposite must be a reference")
        elif owner is not target:
            self.add("error", f.opposite_tok, f"opposite '{f.opposite}' is declared in '{owner.name}', not in "
                                              f"'{target.name}': make the reference type '{owner.name}'")
        elif other.opposite is None:
            self.add("error", f.opposite_tok, f"the opposite is declared on one end only: write '#{f.name}' on "
                                              f"'{target.name}.{other.name}'")
        elif other.opposite != f.name:
            self.add("error", f.opposite_tok, f"'{target.name}.{other.name}' names opposite '{other.opposite}', "
                                              f"not '{f.name}'")
        elif f.kind == "val" and other.kind == "val":
            self.add("error", f.tok, f"both ends of '{f.name}' and '{other.name}' are containments ('val'); make "
                                     f"the end that points to the container 'ref'")

    def super_classes(self, c: Classifier, visited: set) -> List[Classifier]:
        """The supertypes in the order of EClass.getEAllSuperTypes: depth first in 'extends' order, each supertype
        after its own supertypes, each once. Safe for cycles."""
        result = []
        for s in c.supers:
            parent = self.lookup(s.name, self.package_of[id(c)])
            if parent is not None and parent.kind == "class" and id(parent) not in visited:
                visited.add(id(parent))
                result += self.super_classes(parent, visited) + [parent]
        return result

    def all_features(self, c: Classifier) -> list:
        """(owner, feature) in the order of EClass.getEAllStructuralFeatures: the supertypes, then the own features."""
        return [(o, f) for o in self.super_classes(c, {id(c)}) + [c] for f in o.features]

    def check_annotations(self, kind: str, annotations: List[Annotation]):
        counts = {}
        for a in annotations:
            for _, value, _, vtok in a.details:
                if vtok.kind == "string" and "\\\\" in value:
                    self.add("warning", vtok, "Emfatic does not unescape string values: '\\\\' stays two "
                                              "backslashes; write one backslash for a regex escape such as \\d")
            label = a.source.lower()
            if label == "namespace":
                if kind != "package":
                    self.add("warning", a.tok, "@namespace sets the namespace only on a package; on other "
                                               "elements it is a plain annotation")
                    continue
                for key, _, ktok, _ in a.details:
                    if key.lower() not in ("uri", "prefix"):
                        self.add("warning", ktok, f"@namespace takes only 'uri' and 'prefix', not '{key}'")
                continue
            uri = self.labels.get(label, a.source)
            if uri not in ANNOTATION_KEYS:
                continue
            name = LABEL_NAMES[uri]
            counts[uri] = counts.get(uri, 0) + 1
            if counts[uri] == 2:
                self.add("warning", a.tok, f"a second @{name} annotation on one element; EMF reports a duplicate: "
                                           f"merge the details into one annotation")
            allowed = ANNOTATION_KEYS[uri].get(kind)
            if allowed is None:
                self.add("warning", a.tok, f"@{name} is not valid on {article(kind)}; EMF ignores it")
                continue
            for key, value, ktok, vtok in a.details:
                if key not in allowed:
                    hint = ""
                    if uri == EXTENDED_URI and kind in ("attribute", "reference") and key in _EMD_DATATYPE:
                        hint = "; EMF reads this facet from a datatype: declare a datatype with the facet and use it"
                    self.add("warning", ktok, f"@{name} has no key '{key}' on {article(kind)}; EMF ignores it{hint}")
                    continue
                values = ANNOTATION_VALUES.get((uri, kind, key))
                if values and value not in values:
                    self.add("warning", vtok, f"@{name}({key}) on {article(kind)} takes one of: "
                                              f"{', '.join(sorted(values))}")


def article(kind: str) -> str:
    return ("an " if kind[0] in "aeiou" else "a ") + kind


def check_text(text: str) -> List[Finding]:
    try:
        parser = Parser(tokenize(text))
        root = parser.compilation_unit()
    except EmfaticSyntaxError as e:
        return [Finding("error", e.tok.line, e.tok.col, e.message)]
    return Checker(root, parser.imports).run()


def main(argv: List[str]) -> int:
    if not argv:
        print(__doc__.strip().splitlines()[2], file=sys.stderr)
        return 2
    files, status = [], 0
    for arg in argv:
        path = Path(arg)
        if path.is_dir():
            files.extend(sorted(path.rglob("*.emf")))
        elif path.is_file():
            files.append(path)
        else:
            print(f"{arg}: no such file or directory", file=sys.stderr)
            status = 2
    errors = warnings = 0
    for path in files:
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as e:
            print(f"{path}: cannot read: {e}", file=sys.stderr)
            status = 2
            continue
        for f in sorted(check_text(text), key=lambda f: (f.line, f.col)):
            print(f"{path}:{f.line}:{f.col}: {f.severity}: {f.message}")
            errors += f.severity == "error"
            warnings += f.severity == "warning"
    print(f"{len(files)} file(s), {errors} error(s), {warnings} warning(s)")
    return status or (1 if errors else 0)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
