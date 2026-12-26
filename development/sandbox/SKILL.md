---
name: sandbox
description: >
  How to work with the Claude Code Bash sandbox. Use when a Bash command fails because of the
  sandbox, for example with a network, TLS, or permission error, or `Unknown host` from a JVM
  tool. Use before a build that downloads dependencies or container images, and before you give
  the user a command to run.
---

# Sandbox

When a command fails in the sandbox, use a command from the table. If no command in the
table applies, hand the command over. Do not retry a variation of the failed command.

Run each command from the table as its own Bash call. Do not chain, pipe, or redirect it. Do not
prefix it with `cd` or `git -C`. Put the options after the subcommand. Do not set
`allowed_domains`.

| When | Command |
|---|---|
| A Maven build needs a new artifact (`Unknown host`) | Ask the user before you download. Then `mvn dependency:get -Dartifact=<groupId>:<artifactId>:<version>`, without `-f`. Then build in the sandbox. |
| A `docker build` needs a `FROM` image that is not local | Ask the user before you pull. Then `docker pull` the `FROM` image of each stage. Then build without `--pull`. |
| Rename or delete a branch | `git branch -m <old> <new>`, `git branch -d <branch>` |

## Hand over

Give the exact command as `! <command>` in a code block that is not indented. In a worktree
session, the user runs git commands on the main checkout in their own terminal.
