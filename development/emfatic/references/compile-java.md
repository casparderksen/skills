# Compile Emfatic in Java

Use this reference when a project compiles `.emf` files with the Emfatic library, or when you
must compile a model to check it or to write a `.ecore` file. The rules apply to Emfatic 1.1.0.
In Eclipse, read the problem markers of the Emfatic editor, or use "Generate Ecore Model".

## Contents

- [Dependencies](#dependencies)
- [Load a model](#load-a-model)
- [Read the messages](#read-the-messages)
- [Write the .ecore file](#write-the-ecore-file)
- [Imports](#imports)
- [Compile one model from the command line](#compile-one-model-from-the-command-line)

## Dependencies

Emfatic 1.1.0 is on Maven Central. The compiler needs these 7 jars, and Java 17 or later:

```xml
<dependency>
  <groupId>org.eclipse.emfatic</groupId>
  <artifactId>org.eclipse.emfatic.core</artifactId>
  <version>1.1.0</version>
  <exclusions><exclusion><groupId>*</groupId><artifactId>*</artifactId></exclusion></exclusions>
</dependency>
<dependency>
  <groupId>org.eclipse.emfatic</groupId>
  <artifactId>org.eclipse.gymnast.runtime.core</artifactId>
  <version>1.1.0</version>
  <exclusions><exclusion><groupId>*</groupId><artifactId>*</artifactId></exclusion></exclusions>
</dependency>
<dependency>
  <groupId>org.eclipse.emf</groupId>
  <artifactId>org.eclipse.emf.common</artifactId>
</dependency>
<dependency>
  <groupId>org.eclipse.emf</groupId>
  <artifactId>org.eclipse.emf.ecore</artifactId>
</dependency>
<dependency>
  <groupId>org.eclipse.emf</groupId>
  <artifactId>org.eclipse.emf.ecore.xmi</artifactId>
</dependency>
<dependency>
  <groupId>org.eclipse.platform</groupId>
  <artifactId>org.eclipse.equinox.common</artifactId>
</dependency>
<dependency>
  <groupId>org.eclipse.platform</groupId>
  <artifactId>org.eclipse.equinox.registry</artifactId>
</dependency>
```

- Exclude the transitive dependencies of the two Emfatic artifacts. The Gymnast runtime declares
  Eclipse UI and SWT, and its SWT artifact depends on the operating system. The compiler does
  not need them.
- Keep the versions of the EMF and Equinox artifacts in the dependency management of the
  project. These versions work: `emf.common` 2.46.0, `emf.ecore` 2.43.0, `emf.ecore.xmi`
  2.38.0, `equinox.common` 3.21.0, `equinox.registry` 3.12.600.
- Without `org.eclipse.equinox.registry`, loading fails with
  `NoClassDefFoundError: org/eclipse/core/runtime/spi/RegistryStrategy`.

## Load a model

```java
Resource.Factory.Registry registry = Resource.Factory.Registry.INSTANCE;
registry.getExtensionToFactoryMap().putIfAbsent("*", new XMIResourceFactoryImpl());
registry.getExtensionToFactoryMap().putIfAbsent("emf", new EmfaticResourceFactory());

ResourceSet resourceSet = new ResourceSetImpl();
URI uri = URI.createFileURI(path.toAbsolutePath().toString());
EmfaticResource resource = (EmfaticResource) new EmfaticResourceFactory().createResource(uri);
resourceSet.getResources().add(resource);
resource.load(Map.of());
```

- Register the factories in the global registry. Emfatic loads the imports in its own
  `ResourceSet`, which uses the global registry.
- Do not register a factory for the `ecore` extension. Emfatic registers its own fallback only
  when no `ecore` factory exists. The `*` factory loads imported `.ecore` files.
- `load` can throw a `RuntimeException`. For example, an opposite (`#name`) that names an
  attribute gives a `ClassCastException`. Catch it and report it as an error.

## Read the messages

```java
for (ParseMessage message : resource.getParseContext().getMessages()) {
    boolean error = message instanceof ParseError
            || message instanceof EmfaticSemanticWarning.EcoreValidatorDiagnostic;
    // report message.getMessage() and message.getOffset()
}
```

- Read the messages from `getParseContext()`. `Resource.getErrors()` and
  `Resource.getWarnings()` are always empty. A build that checks only `getErrors()` does not
  see an error.
- `ParseError` is an error of the parser or of name resolution. After a syntax error, Emfatic
  does not resolve names, and the package is empty or incomplete.
- A syntax error writes its location in the message text: `at line 5, column 3`. Its offset is
  not reliable. Other messages give a character offset from the start of the file.
- `EmfaticSemanticWarning.EcoreValidatorDiagnostic` is a finding of the Ecore validator, for
  example "A class that is an interface must also be abstract". Emfatic reports it as a
  warning, but the Ecore model is not valid. Treat it as an error.
- Other warnings are Emfatic warnings, for example an unknown key of `@namespace`.
- When `resource.getContents()` is empty, compilation failed. Report an error, also when no
  message exists.
- Emfatic does not report the mistakes in
  [Failures without an error](../SKILL.md#failures-without-an-error). Also run the checker.

## Write the .ecore file

```java
EPackage ePackage = (EPackage) resource.getContents().get(0);
Resource ecore = new XMIResourceFactoryImpl().createResource(URI.createFileURI(target.toString()));
new ResourceSetImpl().getResources().add(ecore);
ecore.getContents().add(EcoreUtil.copy(ePackage));
ecore.save(Map.of(XMLResource.OPTION_URI_HANDLER, emfToEcore));
```

- Write the `.ecore` file only when no error exists.
- Without a URI handler, a type from an imported `.emf` file is written as a reference to the
  `.emf` file, for example `href="../common.emf#//Party"`. A tool that reads `.ecore` files
  cannot resolve it. Map the `.emf` URI to the `.ecore` file of the import:

```java
URIHandlerImpl emfToEcore = new URIHandlerImpl() {
    @Override
    public URI deresolve(URI uri) {
        if ("emf".equals(uri.trimFragment().fileExtension())) {
            String name = uri.trimFragment().trimFileExtension().appendFileExtension("ecore").lastSegment();
            uri = URI.createFileURI(outputDir.resolve(name).toAbsolutePath().toString())
                    .appendFragment(uri.fragment());
        }
        return super.deresolve(uri);
    }
};
```

This handler expects all `.ecore` files in one output directory. Then the reference is
`href="common.ecore#//Party"`.

## Imports

- Emfatic resolves a relative import URI against the `.emf` file.
- An import of a `.emf` file works when the `emf` factory is in the global registry.
- An import of a `.ecore` file loads it as XMI.
- An import that does not load gives the error "Failed to load import model". The types of the
  imported package then do not resolve.

## Compile one model from the command line

To check a model without a project build, write the code above in a single-file Java program,
for example `$TMPDIR/EmfaticCompile.java`. Run it with the 7 jars on the classpath:

```sh
java -cp <jars, separated by ':'> $TMPDIR/EmfaticCompile.java model.emf
```

To get the jars, put the dependencies above in a `pom.xml` in `$TMPDIR`. Then run
`mvn -q dependency:build-classpath -Dmdep.outputFile=$TMPDIR/emfatic.classpath` there. Do not
write these files in the project of the user.
