# Emfatic annotations

Sources: the Emfatic language reference (https://eclipse.dev/emfatic/), `Builder` and
`EmfaticAnnotationMap` of Emfatic 1.1.0, and the EMF annotation validators:
`EcoreAnnotation.ecore`, `ExtendedMetaData.ecore`, `GenModelAnnotatonValidator` with
`GenModel.ecore`, and `BasicEAnnotationValidator`.

## Contents

- [Labels](#labels)
- [How EMF checks a built-in annotation](#how-emf-checks-a-built-in-annotation)
- [@namespace](#namespace)
- [@EmfaticAnnotationMap](#emfaticannotationmap)
- [@Ecore](#ecore)
- [@GenModel](#genmodel)
- [@ExtendedMetaData](#extendedmetadata)
- [Custom annotations](#custom-annotations)

## Labels

| Label | `EAnnotation.source` |
|---|---|
| `Ecore` | `http://www.eclipse.org/emf/2002/Ecore` |
| `GenModel` | `http://www.eclipse.org/emf/2002/GenModel` |
| `ExtendedMetaData` | `http:///org/eclipse/emf/ecore/util/ExtendedMetaData` |
| `EmfaticAnnotationMap` | `http://www.eclipse.org/emf/2004/EmfaticAnnotationMap` |

- Labels are not case-sensitive: `@genmodel` and `@GenModel` are the same.
- The full URI as a string is the same as the label:
  `@"http://www.eclipse.org/emf/2002/GenModel"(documentation="...")`.
- `@namespace` is not an annotation. It sets the namespace of a package.

## How EMF checks a built-in annotation

EMF has a validator for `Ecore`, `GenModel`, and `ExtendedMetaData`. The validator reports a
warning, and the generator ignores the detail, in these cases:

- The key is not valid for the element.
- The annotation is not valid on the element.
- The element has a second annotation with the same source.
- The annotation has references or contents. Emfatic cannot write these.

A detail with more than one value separates the values with spaces:
`@Ecore(constraints="NameNotEmpty UniqueIsbn")`.

## @namespace

```
@namespace(uri="http://example.org/library", prefix="library")
package library;
```

- Valid on the main package and on sub-packages.
- Keys: `uri` (sets `nsURI`) and `prefix` (sets `nsPrefix`). The keys are not case-sensitive.
  Emfatic warns about other keys.

## @EmfaticAnnotationMap

```
@EmfaticAnnotationMap(constraint="http://example.org/constraint")
@namespace(uri="http://example.org/library", prefix="library")
package library;

@constraint(expression="self.pages > 0")
class Book { }
```

- Each key is a new label. Its value is the source URI of the label.
- Emfatic reads the map in the order of the file. Write it before the `package` line, so that
  each label is known before its first use.
- A label maps to one URI. A second mapping of the same label gets a warning.

## @Ecore

| Element | Key | Value |
|---|---|---|
| Package | `validationDelegates` | Delegate URIs, separated by spaces |
| Package | `settingDelegates` | Delegate URIs, separated by spaces |
| Package | `invocationDelegates` | Delegate URIs, separated by spaces |
| Package | `conversionDelegates` | Delegate URIs, separated by spaces |
| Package | `queryDelegates` | Delegate URIs, separated by spaces |
| Package | `schemaLocation` | A URI |
| Class, data type, enum | `constraints` | Constraint names, separated by spaces. Each name is a Java identifier. |
| Operation | `invariant` | `"true"` or `"false"` |

`@Ecore` is not valid on an attribute, a reference, a parameter, or an enum literal.

For each constraint without an expression, the generator writes a validator method to complete.
A delegate gives the expression in an annotation with the delegate URI as source:

```
@Ecore(validationDelegates="http://www.eclipse.org/emf/2002/Ecore/OCL/Pivot")
package library;

@Ecore(constraints="PositivePages")
@"http://www.eclipse.org/emf/2002/Ecore/OCL/Pivot"(PositivePages="pages > 0")
class Book {
  attr int pages;
}
```

## @GenModel

The keys are the attributes of the GenModel class for the element. The generator copies each
value into the GenModel. Values are strings: write `"true"` and `"false"` in quotes.

| Element | Keys |
|---|---|
| Class, map entry | `documentation`, `labelFeature`, `image`, `provider`, `dynamic` |
| Data type | `documentation`, `create`, `convert`, `propertyEditorFactory` |
| Enum | `documentation`, `create`, `convert`, `propertyEditorFactory`, `typeSafeEnumCompatible` |
| Enum literal | `documentation` |
| Attribute, reference | `documentation`, `get`, `suppressedGetVisibility`, `suppressedSetVisibility`, `suppressedIsSetVisibility`, `suppressedUnsetVisibility`, `property`, `notify`, `children`, `createChild`, `propertyCategory`, `propertyDescription`, `propertyFilterFlags`, `propertyMultiLine`, `propertySortChoices`, `propertyEditorFactory` |
| Operation | `documentation`, `body`, `suppressedVisibility` |
| Parameter | `documentation` |
| Package | The keys of GenPackage and of GenModel. See below. |

The keys that you use most:

| Key | Element | Meaning |
|---|---|---|
| `documentation` | All | The Javadoc text of the element |
| `body` | Operation | The Java body of the generated method |
| `get` | Attribute, reference | The Java body of the getter, for a derived feature |
| `create`, `convert` | Data type | The Java body of the method that converts a string to a value, and back |
| `suppressedGetVisibility` (and `Set`, `IsSet`, `Unset`) | Attribute, reference | `"true"` hides the accessor in the interface |
| `suppressedVisibility` | Operation | `"true"` hides the operation in the interface |
| `labelFeature` | Class | The name of the attribute that the editor shows as label |
| `property` | Attribute, reference | `Editable`, `Readonly`, or `None` in the property sheet |
| `basePackage` | Package | The Java package that contains the generated package |
| `prefix` | Package | The prefix of the generated `Package` and `Factory` class names |
| `modelDirectory` | Package | The source folder of the generated model code |
| `copyrightText` | Package | The copyright header of the generated files |
| `complianceLevel` | Package | The Java version of the generated code, for example `"8.0"` |

GenPackage keys on a package: `prefix`, `basePackage`, `resource`, `disposableProviderFactory`,
`adapterFactory`, `loadInitialization`, `interfacePackageSuffix`, `metaDataPackageSuffix`,
`classPackageSuffix`, `utilityPackageSuffix`, `providerPackageSuffix`,
`presentationPackageSuffix`, `testsPackageSuffix`, `generateExampleClass`, `literalsInterface`,
`dataTypeConverters`, `multipleEditorPages`, `generateModelWizard`,
`extensibleProviderFactory`, `childCreationExtenders`, `contentTypeIdentifier`,
`fileExtensions`, `publicationLocation`, `documentation`, `loadInitializationFileExtension`,
`familyTreeInitialization`.

GenModel keys on a package: `copyrightText`, `modelDirectory`, `creationCommands`,
`creationIcons`, `creationSubmenus`, `editDirectory`, `editorDirectory`, `modelPluginID`,
`templateDirectory`, `runtimeJar`, `foreignModel`, `dynamicTemplates`, `redirection`,
`forceOverwrite`, `nonExternalizedStringTag`, `modelName`, `modelPluginClass`,
`editPluginClass`, `editorPluginClass`, `updateClasspath`, `generateSchema`, `nonNLSMarkers`,
`staticPackages`, `modelPluginVariables`, `rootExtendsInterface`, `rootExtendsClass`,
`rootImplementsInterface`, `suppressEMFTypes`, `suppressEMFMetaData`, `suppressEMFModelTags`,
`suppressInterfaces`, `featureMapWrapperInterface`, `featureMapWrapperInternalInterface`,
`featureMapWrapperClass`, `runtimeCompatibility`, `richClientPlatform`,
`reflectiveDelegation`, `codeFormatting`, `commentFormatting`, `testsDirectory`,
`testSuiteClass`, `booleanFlagsField`, `booleanFlagsReservedBits`, `importerID`,
`bundleManifest`, `featureDelegation`, `containmentProxies`, `minimalReflectiveMethods`,
`suppressContainment`, `suppressNotification`, `arrayAccessors`, `suppressUnsettable`,
`facadeHelperClass`, `complianceLevel`, `suppressGenModelAnnotations`, `copyrightFields`,
`binaryCompatibleReflectiveMethods`, `publicConstructors`, `templatePluginVariables`,
`providerRootExtendsClass`, `editPluginID`, `editPluginVariables`, `editorPluginID`,
`editorPluginVariables`, `testsPluginID`, `testsPluginVariables`, `optimizedHasChildren`,
`tableProviders`, `colorProviders`, `fontProviders`, `runtimeVersion`, `language`,
`packedEnums`, `interfaceNamePattern`, `classNamePattern`, `operationReflection`,
`richAjaxPlatform`, `runtimePlatform`, `importOrganizing`, `pluginKey`, `decoration`,
`styleProviders`, `cleanup`, `oSGiCompatible`, `eclipsePlatformVersion`, `modelDocumentation`,
`autoResizeProperties`, `autoExpandProperties`, `findAction`, `expandAllAction`,
`collapseAllAction`, `revertAction`, `codeStyle`, `oSGiStyle`.

## @ExtendedMetaData

`ExtendedMetaData` maps the model to XML Schema: XML names, content kinds, and facets.

| Element | Key | Value |
|---|---|---|
| Package | `qualified` | `"true"` or `"false"`: element names are qualified with the namespace |
| Class, map entry | `name` | The XML name. An empty name (`""`) marks the document root. |
| Class, map entry | `kind` | `empty`, `simple`, `mixed`, or `elementOnly` |
| Data type | `name` | The XML name |
| Data type | `baseType` | The name of the data type that this data type restricts |
| Data type | `itemType` | The item data type of a list type. The instance class is a `java.util.List`. |
| Data type | `memberTypes` | The member data types of a union type, separated by spaces |
| Data type | `whiteSpace` | `preserve`, `replace`, or `collapse` |
| Data type | `enumeration` | The allowed values, separated by spaces |
| Data type | `pattern` | An XML Schema regular expression |
| Data type | `totalDigits`, `fractionDigits` | An integer. Only for a `java.math.BigDecimal` instance class. |
| Data type | `length`, `minLength`, `maxLength` | An integer. For a string, a list, or an array. |
| Data type | `minInclusive`, `minExclusive`, `maxInclusive`, `maxExclusive` | A value of the data type. For a comparable instance class. |
| Enum | `name` | The XML name. The facets of a data type are not valid on an enum. |
| Attribute, reference | `name` | The XML name of the element or attribute |
| Attribute, reference | `namespace` | The XML namespace. `##targetNamespace` is the namespace of the package. |
| Attribute | `kind` | `simple`, `attribute`, `attributeWildcard`, `element`, `elementWildcard`, or `group` |
| Reference | `kind` | `simple`, `attribute`, or `element` |
| Attribute, reference | `wildcards` | For a wildcard kind: `##any`, `##local`, namespaces separated by spaces, or `!##ns` for each namespace except `ns` |
| Attribute, reference | `processing` | For a wildcard kind: `strict`, `lax`, or `skip` |
| Attribute, reference | `group` | The name of the group feature that holds this feature |
| Attribute, reference | `affiliation` | The name of the substitution group head, in the document root |

- Put facets on a data type, not on an attribute. EMF reads a facet only from a data type:

  ```
  @ExtendedMetaData(maxLength="13", pattern="\d{13}")
  datatype Isbn : java.lang.String;

  class Book {
    @ExtendedMetaData(kind="element", name="isbn")
    attr Isbn[1] isbn;
  }
  ```

- Write a pattern with one backslash for each backslash in the regular expression. Emfatic
  does not unescape strings.
- `ExtendedMetaData` is not valid on an operation, a parameter, or an enum literal.

## Custom annotations

- Any label that is not built-in, and any string, is a custom source:
  `@AggregateRoot`, `@"http://example.org/ddd"(kind="entity")`.
- A custom annotation takes any keys and values. Emfatic and EMF do not check them.
- A tool that reads the annotation defines its keys. Follow the documentation of that tool.
- To give a custom source a short label, use `@EmfaticAnnotationMap`.
