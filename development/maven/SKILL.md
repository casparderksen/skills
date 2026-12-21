---
name: maven
description: >
  Maven best practices. Use when you edit Maven build files (`pom.xml`).
---

# Maven

## Structure

- A project with one module has one `pom.xml` at the project root.
- A project with several modules has a parent POM. The parent POM manages only versions and
  plugin configuration. Do not put build logic or dependencies in the parent POM.
- Use a BOM (`<dependencyManagement>`) to keep the dependency versions in one location.

## Dependencies

- Declare test-scoped dependencies with `<scope>test</scope>`.
- Never write a version in `<dependency>`.
- Do not pin a version that an imported BOM already controls. Let the BOM control the version.

## Plugins

- Pin all plugin versions explicitly in `<build><pluginManagement>`. Never use the default
  versions of Maven.
- Put plugin configuration in `<pluginManagement>`, not in each module.
- Each project must have these plugins:

| Plugin | Purpose |
|--------|---------|
| `maven-compiler-plugin` | Enforces the Java version and the compiler flags |
| `maven-surefire-plugin` | Runs unit tests (`*Test`) |
| `maven-failsafe-plugin` | Runs integration tests. Bound to `verify`. |
| `spotless-maven-plugin` | Formats code |
| `maven-enforcer-plugin` | Enforces the Java version and the Maven version. Prevents banned dependencies. |
| `jacoco-maven-plugin`   | Measures test coverage and enforces its thresholds |
| `maven-checkstyle-plugin` | Checks the code style with Checkstyle |
| `maven-pmd-plugin` | Finds code problems with PMD |
| `spotbugs-maven-plugin` | Finds bug patterns with SpotBugs |

- Pin the Checkstyle engine as a dependency of `maven-checkstyle-plugin`, in a
  `checkstyle.version` property. The default engine of the plugin (9.3) cannot parse record
  patterns or `when` guards.

```xml
<plugin>
  <artifactId>maven-checkstyle-plugin</artifactId>
  <dependencies>
    <dependency>
      <groupId>com.puppycrawl.tools</groupId>
      <artifactId>checkstyle</artifactId>
      <version>${checkstyle.version}</version>
    </dependency>
  </dependencies>
</plugin>
```

## Properties

- Define all reusable values (versions, paths, flags) in `<properties>`.
- Java version: `<maven.compiler.release>25</maven.compiler.release>`.
- Encoding: `<project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>`.

## Testcontainers images

- Pin each image to an exact tag (`postgres:17.2-alpine`). Never use a floating tag (`latest`,
  `17`, `17-alpine`).
- Define the image only in a property of the parent POM. Never write the image or its tag in a
  test.
- Pass the property to the tests through Failsafe:

```xml
<!-- parent POM -->
<properties>
  <postgres.image>postgres:17.2-alpine</postgres.image>
</properties>
...
<pluginManagement>
  <plugins>
    <plugin>
      <artifactId>maven-failsafe-plugin</artifactId>
      <configuration>
        <systemPropertyVariables>
          <postgres.image>${postgres.image}</postgres.image>
        </systemPropertyVariables>
      </configuration>
    </plugin>
  </plugins>
</pluginManagement>
```

```java
new PostgreSQLContainer<>(DockerImageName.parse(System.getProperty("postgres.image")))
```

## Profiles

- Use profiles only for environments or build variants, for example `native` or `docker-push`.
- A profile must never change dependency versions or the test scope.
- A profile is active only when you select it (`-P<name>`). The default build must succeed when
  no profile is active.
