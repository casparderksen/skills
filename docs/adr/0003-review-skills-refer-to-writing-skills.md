# Review Skills Refer to Writing Skills

A review skill defines only the review procedure. It reviews the code against the writing skills,
for example `software-design`, `hex-architecture`, and `java`, and against the ADRs. Quality must
be built in when the code is written, so the agent that writes the code and the review apply the
same rules.

## Considered Options

- Standards in each review skill — the writing agent does not load the review rules, and the rules
  repeat and conflict between skills.
