---
name: sandbox
description: >
  How to work with the Claude Code Bash sandbox. Use when a Bash command fails because of the
  sandbox, for example with a network, TLS, or permission error, or `Unknown host` from a JVM
  tool. Use when a build or a subagent reports a missing artifact or image. Use before a build
  that downloads dependencies or container images, before you set `allowed_domains` for Maven,
  and before you give the user a command to run.
---

# Sandbox

When a command fails in the sandbox, use a command from the table. If no command in the
table applies, hand the command over. Do not retry a variation of the failed command.

Run each command from the table as its own Bash call. Do not chain, pipe, or redirect it. Do not
prefix it with `cd` or `git -C`. Put the options after the subcommand. Do not set
`allowed_domains`: Maven ignores the proxy of the sandbox, so `allowed_domains` does not help.

Before a download, ask the user a yes/no question that names the artifacts or images. If the
user already allowed the download, do not ask again. When the user allows it, run the command
from the table yourself. The settings run it outside the sandbox. Do not hand it over.

| When | Command |
|---|---|
| A Maven build needs a new artifact (`Unknown host`, or a transfer failure that "was cached in the local repository") | Ask the user before you download. Then `mvn dependency:get -U -Dartifact=<groupId>:<artifactId>:<version>` for each artifact, without `-f`. `-U` retries a download that failed before. Then build in the sandbox. |
| A `docker build` needs a `FROM` image that is not local | Ask the user before you pull. Then `docker pull` the `FROM` image of each stage. Then build without `--pull`. |
| Rename or delete a branch | `git branch -m <old> <new>`, `git branch -d <branch>` |

## Hand over

Give the exact command as `! <command>` in a code block that is not indented. In a worktree
session, the user runs git commands on the main checkout in their own terminal.
