# Emfatic syntax

Sources: the Emfatic language reference (https://eclipse.dev/emfatic/), and the grammar
(`Emfatic2.jj`), the type resolution (`Connector`), and the basic types (`EmfaticBasicTypes`)
of Emfatic 1.1.0.

## Contents

- [File](#file)
- [Packages and imports](#packages-and-imports)
- [Classes](#classes)
- [Data types](#data-types)
- [Enums](#enums)
- [Map entries](#map-entries)
- [Type expressions](#type-expressions)
- [Basic types](#basic-types)
- [Multiplicity](#multiplicity)
- [Attributes, references, and modifiers](#attributes-references-and-modifiers)
- [Operations](#operations)
- [Generics](#generics)
- [Annotations](#annotations)
- [Lexical rules](#lexical-rules)

## File

```
@namespace(uri="http://example.org/library", prefix="library")
package library;

import "platform:/resource/common/model/common.ecore";

class Library { ... }
```

A file has this order: the annotations of the main package, `package name;`, the imports, then
the declarations. Declarations are classes, interfaces, data types, enums, map entries, and
sub-packages, in any order.

## Packages and imports

- `package name;` declares the main package. The name can be qualified (`org.example`).
- `@namespace(uri="...", prefix="...")` sets `nsURI` and `nsPrefix`. The keys are not
  case-sensitive. Without `@namespace`, `nsURI` is the package name.
- `package sub { ... }` declares a sub-package. It can contain the same declarations as a file,
  and other sub-packages. EMF tools do not support sub-packages well.
- `import "uri";` loads an Ecore model. A relative URI resolves against the `.emf` file.
  Emfatic reports "Failed to load import model" when the URI does not load.
- `import alias = "uri";` is valid, but Emfatic does not use the alias to resolve types.
- Every file imports the Ecore package. Its name is `ecore`.

## Classes

```
class C1 { }                         // abstract=false, interface=false
abstract class C2 { }                // abstract=true
abstract interface I1 { }            // abstract=true, interface=true
class C extends A, B { }             // supertypes; there is no "implements"
class Box<T extends Item> extends Base<T> : org.example.Box { }  // instance class name
```

- EMF requires an interface to be abstract. Write `abstract interface`. A plain `interface`
  compiles, but the Ecore validator rejects it.

The order is: `abstract`, `class` or `interface`, the name, the type parameters, `extends`,
`:` and the instance class, then the body.

## Data types

```
datatype EInt : int;
datatype Money : java.math.BigDecimal;
transient datatype Handle : java.lang.Object;   // serializable=false
datatype Bytes : "byte[]";                      // quotes for [ ] < >
datatype Inner : org.example.Outer$Inner;       // $ for a nested class
```

A data type needs an instance class name. A data type takes no type parameters.

## Enums

```
enum Status {
  DRAFT;          // value 0
  ACTIVE = 3;     // value 3
  CLOSED;         // value 4
  @GenModel(documentation="Removed.") DELETED;
}
```

- Each literal ends with `;`.
- A value is an integer of 0 or more. A literal without a value gets the previous value plus 1.
  The first literal without a value gets 0.
- An enum takes no modifiers and no type parameters.

## Map entries

```
mapentry StringToBook : String -> Book;

class Library {
  val StringToBook[*] index;
}
```

- `mapentry` creates a class with the instance class `java.util.Map$Entry`, and the features
  `key` and `value`.
- A data type key or value becomes an attribute. A class key or value becomes a reference
  without containment.
- The key and the value can have a multiplicity. They cannot have modifiers, `attr`, `ref`, or
  `val`.

## Type expressions

A type expression is a simple or qualified name, then optional type arguments, then an optional
multiplicity: `String`, `ecore.EMap<String, Book>`, `library.Book[*]`.

Emfatic resolves a name in this order:

1. A simple name: a type parameter of the class or the operation.
2. A simple name: a classifier of the same package.
3. A simple name: a basic type.
4. A simple or qualified name: from the same package outwards to the main package, through the
   names of sub-packages (`sub.Shelf`).
5. A qualified name: `pkg.Name`, where `pkg` is the name of an imported `EPackage`. The Ecore
   package has the name `ecore`. Emfatic tries the Ecore package before the imports.

A type that does not resolve gets the error "Failed to resolve type". The feature has no type.

## Basic types

These names resolve without a package. All are data types, except `EObject` and `EClass`.

| Emfatic name | Ecore classifier | Java type |
|---|---|---|
| `boolean` | `EBoolean` | `boolean` |
| `Boolean` | `EBooleanObject` | `java.lang.Boolean` |
| `byte` | `EByte` | `byte` |
| `Byte` | `EByteObject` | `java.lang.Byte` |
| `char` | `EChar` | `char` |
| `Character` | `ECharacterObject` | `java.lang.Character` |
| `double` | `EDouble` | `double` |
| `Double` | `EDoubleObject` | `java.lang.Double` |
| `float` | `EFloat` | `float` |
| `Float` | `EFloatObject` | `java.lang.Float` |
| `int` | `EInt` | `int` |
| `Integer` | `EIntegerObject` | `java.lang.Integer` |
| `long` | `ELong` | `long` |
| `Long` | `ELongObject` | `java.lang.Long` |
| `short` | `EShort` | `short` |
| `Short` | `EShortObject` | `java.lang.Short` |
| `Date` | `EDate` | `java.util.Date` |
| `String` | `EString` | `java.lang.String` |
| `Object` | `EJavaObject` | `java.lang.Object` |
| `Class` | `EJavaClass` | `java.lang.Class` |
| `EObject` | `EObject` | `org.eclipse.emf.ecore.EObject` |
| `EClass` | `EClass` | `org.eclipse.emf.ecore.EClass` |

These Ecore names also resolve without a package: `EBoolean`, `EByte`, `EChar`, `EDouble`,
`EFloat`, `EInt`, `ELong`, `EShort`, their `...Object` forms, `EDate`, `EString`,
`EJavaClass`, `EJavaObject`, `EBigInteger`, `EBigDecimal`, `EResource`, `EResourceSet`,
`EEnumerator`, `EEList`, `ETreeIterator`.

Write `ecore.` before each other Ecore classifier, for example `ecore.EAttribute`,
`ecore.EByteArray`, `ecore.EMap`, `ecore.EFeatureMapEntry`.

## Multiplicity

| Emfatic | lowerBound | upperBound |
|---|---|---|
| none | 0 | 1 |
| `[?]` | 0 | 1 |
| `[]` | 0 | -1 (unbounded) |
| `[*]` | 0 | -1 |
| `[+]` | 1 | -1 |
| `[1]` | 1 | 1 |
| `[n]` | n | n |
| `[m..n]` | m | n |
| `[5..*]` | 5 | -1 |
| `[1..?]` | 1 | -2 (unspecified) |

## Attributes, references, and modifiers

The form of a member is: annotations, modifiers, the keyword, the type with multiplicity, then
the name.

```
class Book {
  id attr String[1] isbn;
  attr int pages = 0;
  attr String title = "Untitled";
  attr char grade = 'A';
  !unique attr String[*] tags;
  ref Author[+]#books authors;
  val Chapter[*] chapters;
  readonly transient !resolve ref Library[1]#books library;
}
```

| Keyword | Creates |
|---|---|
| `attr` | `EAttribute` |
| `ref` | `EReference`, `containment=false` |
| `val` | `EReference`, `containment=true` |
| `op` | `EOperation` |

| Modifier | Sets | Applies to |
|---|---|---|
| `readonly` | `changeable=false` | attribute, reference |
| `volatile` | `volatile=true` | attribute, reference |
| `transient` | `transient=true` | attribute, reference |
| `unsettable` | `unsettable=true` | attribute, reference |
| `derived` | `derived=true` | attribute, reference |
| `unique` | `unique=true` (default true) | attribute, reference, operation, parameter |
| `ordered` | `ordered=true` (default true) | attribute, reference, operation, parameter |
| `resolve` | `resolveProxies=true` (default true) | reference |
| `id` | `iD=true` | attribute |

- `!` before a modifier sets the value to false: `!unique`, `!ordered`, `!resolve`.
- `#name` after the type names the opposite reference: `ref Author[+]#books authors;`.
- A default value is `true`, `false`, an integer with an optional `-`, a string, or a
  character. Only an attribute takes a default value.

## Operations

```
class Library {
  op Book[?] findBook(String title) throws NotFound;
  op void clear();
  op int count(@GenModel(documentation="The status.") Status status, boolean all);
  op <T extends Book> T first(ecore.EEList<T> books);
}
```

- `void` means no result. The result type can have a multiplicity.
- A parameter is: annotations, modifiers, the type with multiplicity, the name, then
  annotations.
- `throws` lists one or more types.
- An operation has no body. Put the body in `@GenModel(body="...")`.
- Do not overload: give each operation of a class a different name.

## Generics

- Type parameters: `class Box<T>`, `class Pair<K, V extends Comparable<K>>`,
  `class Node<T extends A & B>`.
- Type parameters of an operation come after `op`: `op <T> T get(T x);`.
- Type arguments: `ecore.EEList<Book>`, `Box<? extends Item>`, `Box<? super Item>`.
- A wildcard (`?`) is valid only as a type argument.

## Annotations

```
@"http://source/uri"(key1="value1", "key2"="value2")
@label(key.a="value1", key.b=value2)
@marker
@marker()
package test;
```

- The source, each key, and each value is a string or a qualified identifier.
- The parentheses are optional, and the list in them can be empty.
- An annotation goes before the element. A parameter and an enum literal can also have
  annotations after the name.
- Emfatic does not unescape strings. In an annotation value, only `\"` becomes `"`.
- Labels and their keys: [`annotations.md`](annotations.md).

## Lexical rules

- An identifier starts with a letter or `_`, then letters, digits, or `_`. Letters include
  Latin-1 and many Unicode letters. `$` is not part of an identifier: it separates the parts of
  a Java class name, like `.`.
- `~` before an identifier makes a keyword a name. The `~` is not part of the name.
- Keywords are case-sensitive.
- Comments: `// ...` up to a line break, and `/* ... */`. A `//` comment must end with a line
  break, also on the last line.
- A string is in double quotes. A character is in single quotes.
- An integer is one or more digits.
