# SpotBugs compliance

**`EI_EXPOSE_REP` and `EI_EXPOSE_REP2` (mutable field or record component):** SpotBugs tracks
the assigned value, not the declared type. This rule also applies to records. A copy in the
constructor clears `EI_EXPOSE_REP2`. The accessor warning also clears when the stored value is
immutable. Use the first remedy that fits:

1. Use `List.copyOf`, `Map.copyOf`, or `Set.copyOf` in the constructor. The result is immutable,
   both warnings clear, and the record stays a record.
2. Change the type: use `Instant`, not `Date`, and `String`, not `char[]`. `Date`, `Calendar`,
   and arrays also need a copy on read. This shows that the type is wrong.
3. A component that you cannot copy (`InputStream`, `Socket`, a third-party model object), when
   you need only values from it: get the values in a static factory. Do not store the object.
4. An object that you cannot copy and that is really part of the state: change the record to a
   `final class` with explicit accessors.
5. A collaborator injected through the constructor, or a resource that a framework manages (ORM
   session, transaction manager, connection pool): this is a shared instance. A copy is wrong,
   not only impossible. Only in this case is `@SuppressFBWarnings("EI_EXPOSE_REP2")` correct. Put
   it on the constructor, never on the class. Name the types in the justification.

For all remedies except remedy 5, `@SuppressFBWarnings` follows the consent rule in
`static-analysis.md`. Never add an `excludeFilterFile` entry. The warning is correct. Only the
risk is not visible yet.

SpotBugs finds mutability from method names: it compares them with its `SETTER_LIKE_PREFIXES`.
Fluent methods that return the class itself are exempt. Thus two collaborators with the same
behavior can differ only by name. Never rename a method to avoid the warning.
