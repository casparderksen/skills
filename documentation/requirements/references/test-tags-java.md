# Test tags: Java (JUnit 5)

Write one tag for each requirement that the test verifies.

```java
@Test
@Tag("req:outbox/F1.2")
void send_shouldReject_whenNoTransactionActive() { … }
```

Run the tests of one requirement:

```bash
mvn test -Dgroups='req:outbox/F1.2'
```

Gradle: `useJUnitPlatform { includeTags 'req:outbox/F1.2' }`.
