---
name: emfatic
description: >
  Rules to write and review Emfatic models (`.emf`), the textual syntax of EMF Ecore
  metamodels. Use when you write, edit, read, or review a `.emf` file or Emfatic source, design an
  Ecore metamodel, or convert between Ecore and Emfatic. Use when an Ecore model from Emfatic has
  an empty package, a missing or null type, a missing opposite, or untyped operation parameters.
  Has a checker for syntax errors and for mistakes that Emfatic does not report.
---

# Emfatic

Rules for Emfatic 1.1.0. Full syntax: [`references/syntax.md`](references/syntax.md). Keys of
the built-in annotations: [`references/annotations.md`](references/annotations.md).

## Modes

- **Write**: follow the rules. Then run the check.
- **Review**: also to debug a model that does not compile or gives a wrong Ecore model.
  1. Run the check, and compile when the project can.
  2. For a wrong Ecore model without an error, find the symptom in
     [Failures without an error](#failures-without-an-error).
  3. Apply the [review checklist](#review-checklist).
  4. Report each finding and its fix. Do not change the model unless the user asks.
  5. A request to fix errors covers only technical errors, not domain decisions such as
     multiplicities and `id` modifiers.

## Check

```sh
python3 <skill directory>/scripts/check-emfatic.py <file.emf | directory> ...
```

- Run it after each change. It needs only Python 3.9 or later, no Eclipse or Java.
- Output: `<path>:<line>:<column>: error|warning: <message>`. Exit code 1 on an error.
- Fix each error: it stops the compilation or gives a wrong Ecore model.
- Fix each warning, or tell the user why it stays.
- The checker does not read imported models. It cannot check a type qualified with an imported
  package.

## Compile

The checker does not replace the compiler. To compile a model, to write a `.ecore` file, or to
fix the Emfatic loader of a build, read [`references/compile-java.md`](references/compile-java.md).

## File structure

1. Write `@namespace(uri="...", prefix="...")` before `package`. Without it, the `nsURI` is the
   package name.
2. One main package for each file: `package name;`, without braces.
3. Write each `import` directly after `package`. Elsewhere it is a syntax error.
4. Do not use sub-packages (`package sub { ... }`): many EMF tools do not support them. Use one
   file for each package, and import it.
5. End the file with a line break. A `//` comment on the last line without one is a syntax error.

## Names

- Keywords: `abstract`, `attr`, `class`, `datatype`, `derived`, `enum`, `extends`, `false`,
  `id`, `import`, `interface`, `mapentry`, `op`, `ordered`, `package`, `readonly`, `ref`,
  `resolve`, `super`, `throws`, `transient`, `true`, `unique`, `unsettable`, `val`, `void`,
  `volatile`.
- A keyword as a name is a syntax error, also in a package name or a part of a qualified name.
  Write `~` before it: `~id`. The `~` is not part of the name.
- Quote an instance class that has a keyword in its name:
  `datatype XmlDate : "javax.xml.datatype.XMLGregorianCalendar";`.
- Classifier names are unique in a package.

## Types

- A simple name resolves in this order. The first match wins.
  1. A type parameter of the class or the operation.
  2. A classifier of the same package.
  3. A basic type.
  4. A classifier of an enclosing package, from the innermost package outward.
- In a sub-package, a basic type hides a classifier of an enclosing package. In
  `package billing { ... }`, `String` is `EString`, also when the main package declares
  `class String`.
- A qualified name resolves as a path of sub-packages from the same package or an enclosing
  package, then from the Ecore package, then from each import.
- Basic types: Java names (`String`, `int`, `Integer`, `boolean`, `Date`, `Object`, ...) and some
  Ecore names (`EString`, `EInt`, `EBigDecimal`, `EObject`, `EClass`, ...), see the
  [table](references/syntax.md#basic-types). Write `ecore.` before other Ecore classifiers:
  `ecore.EAttribute`, `ecore.EMap`.
- Qualify an imported type with the name of the imported `EPackage`: `library.Book`. The
  `import` alias and a simple name do not resolve it.
- Do not qualify with the own package: `shop.Order` in package `shop` does not resolve.
- `attr` takes a data type or an enum. `ref` and `val` take a class.
- `Date` is `java.util.Date`, a point in time. For a calendar date, write
  `datatype LocalDate : java.time.LocalDate;`.
- Quote an instance class with `[`, `]`, `<`, or `>`: `datatype Bytes : "byte[]";`.
- EMF loads a value of your own data type only with a `String` constructor or a static
  `valueOf(String)` of the instance class. Other classes, for example `LocalDate`, `Instant`,
  and `UUID`, need a converter in the app, or `@GenModel(create="...", convert="...")`. Tell
  the user.

## Classes

- Write `abstract interface`: EMF requires an interface to be abstract.
- Write `extends A, B` before `: InstanceClass`. There is no `implements`.

## Multiplicity and identifiers

Apply when you write or review a model.

- The default is `[0..1]`. Write `[1]` for a required feature, `[+]` for a required collection.
- A feature is required when its object has no meaning without it: the number of an invoice,
  the amount of a payment, the product of a stock item, the name of a person.
- Mark the identifier with `id`: `id attr String[1] isbn;`. An identifier is `[1]`. Mark at
  most one attribute in a class: EMF uses only the first `id` attribute.
- An identifier finds or refers to one object. Typical names: `id`, `number`, `code`, `key`,
  `sku`, `isbn`, and names that end with `Id`, `Number`, or `Code`. Examples: `Invoice.number`,
  `Book.isbn`, `Account.iban`.
- Do not mark an attribute that identifies a different object: an ID is unique in the resource.
  `InvoiceLine.productCode` is `[1]`, not `id`, because two invoices can contain the same
  product.
- When the domain is unclear, follow the examples. Report each such decision.

## Features and operations

- Write modifiers before `attr`, `ref`, `val`, or `op`: `!unique attr String[*] tags;`.
- Write the multiplicity directly after the type: `Item[0..4]`.
- `unique`, `ordered`, and `resolve` are true by default. Write `!` before one to make it false.
- `val` is a containment: the container owns the object. An object has at most one container.
  `ref` is an association without ownership.
- A feature name is unique in all features of a class: its own features and the features of
  all its supertypes. Two supertypes cannot declare the same feature name. EMF reports a clash.
- Opposites: write `#name` on both ends: `val Book[*]#library books;` and
  `ref Library[1]#books library;`.
  - Write the multiplicity before `#`: `Book[*]#library`.
  - Emfatic looks up `#name` in the features of the supertypes first, then in the features of
    the type. The first feature with the name wins.
  - Declare the opposite in the type of the reference, not in a superclass.
  - At most one end is `val`.
- Only `attr` takes a default value: `true`, `false`, an integer, a string, or a character.
- Operation names are unique in a class. With an overload, the parameters of the second
  operation get no type.
- An operation has no body. Write the Java body in `@GenModel(body="...")`.

## Enums

- End each literal with `;`, not `,`.
- `= n` sets the value, an integer of 0 or more. Without it, the first value is 0 and each next
  value is the previous plus 1. The value is not the ordinal, which is the position.

## Map entries

- Write `mapentry Name : KeyType -> ValueType;`, without `attr`, `ref`, `val`, or modifiers.
- A class key or value becomes a reference without containment.
- Hold the map with a containment: `val Name[*] entries;`.

## Annotations

- Write `@source` or `@source(key="value", ...)` before the element, or after the
  name of a parameter or enum literal: `int b @after(k="v")`.
- A source, key, or value is a quoted string or an identifier. Quote numbers, keywords, and
  URIs: `@ExtendedMetaData(maxLength="10")`.
- Emfatic does not unescape strings. In an annotation value, only `\"` becomes `"`. In a default
  value, nothing changes. Write `pattern="\d{4}"`, not `pattern="\\d{4}"`.
- The labels `Ecore`, `GenModel`, `ExtendedMetaData`, and `EmfaticAnnotationMap` map to the EMF
  source URIs. They are not case-sensitive. Write this case.
- For a built-in label, use only the keys in `references/annotations.md`, on the correct element.
  EMF ignores other keys. Write one annotation for each label on an element.
- A custom annotation takes any keys. Its source is the label: `@AggregateRoot` has the source
  `AggregateRoot`. To map a label to a URI, write `@EmfaticAnnotationMap(label="uri")` before
  `package`.
- `@namespace` takes only the keys `uri` and `prefix`.

## Failures without an error

`Resource.getErrors()` does not report these failures.

| Symptom | Cause | Fix |
|---|---|---|
| Empty package, or missing classifiers | Syntax error, for example a keyword as a name, or a `//` comment on the last line without a line break | Run the check. Fix the syntax error. |
| A feature or parameter has a null `eType` | Unresolved type: a misspelling, an own-package qualifier, a missing `ecore.` or package qualifier | Run the check. Correct the type name. |
| Untyped operation parameters | Two operations of a class have the same name | Rename one operation. |
| A reference has no opposite | `#name` does not name a reference of the type | Correct `#name`. Write `#` on both ends. |
| Loading fails with `ClassCastException` | `#name` names an attribute | Name the opposite reference. |
| A regex or path in an annotation has `\\` | Emfatic does not unescape strings | Write one backslash. |
| The `nsURI` is the package name | `@namespace` is missing | Write `@namespace` before `package`. |
| Generated code ignores an annotation detail | Unknown key, or a key on the wrong element | Use a key from `references/annotations.md` on the correct element. |

## Review checklist

1. Run the check. Each error is a finding.
2. Containment: an object without meaning apart from its owner is a `val` of the owner. A class
   is the `val` type in one class only, unless one owner at a time is the intent.
3. Opposites: a navigation in two directions is one opposite pair.
4. [Multiplicity and identifiers](#multiplicity-and-identifiers): `[1]` or `[+]` for each
   required feature, `[*]` or `[0..n]` for each collection, `id` on the identifier.
5. Types: an enum for a closed set of values. A data type, not `String`, for a date, an amount,
   or a value with its own rules.
6. Inheritance: a class that only groups common features is `abstract`. A type without
   instances is an `abstract interface`.
7. Documentation: `@GenModel(documentation="...")` on each class, and on each feature whose
   name does not show its meaning.
8. Names: UpperCamelCase for classes and enums, lowerCamelCase for features, operations, and
   parameters, UPPER_SNAKE_CASE for enum literals. A collection has a plural name.
9. Annotations: only valid keys. Run the check again.
