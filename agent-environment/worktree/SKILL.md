---
name: worktree
description: >
  How to run guarded git commands in a Claude Code worktree session yourself. Use when a git
  command fails with "This session is isolated in the worktree", when `git worktree remove` or
  `git branch` fails in the sandbox, and when you merge or clean up the branch of the session.
  Use before you give the user a git command in a worktree session.
---

# Worktree

In a worktree session, fix a refused or failed git command with the table. Do not hand it to the
user. Do not ask the user before you call `ExitWorktree` with `keep`.

Run `git worktree remove` and `git branch` each as its own Bash call, without `git -C`.

| When | Do |
|---|---|
| A command must run on the main checkout, for example a merge into the base | Call `ExitWorktree` with `keep`. Run the command in the main checkout. Merge into the base with `git merge --ff-only <branch>`, without `git checkout` or `git pull`. To go back, call `EnterWorktree` with `path: <worktree path>`. |
| `git merge --ff-only <branch>` fails because the base moved ahead | In the worktree, `git merge <base>`. Rebase only a short branch whose commit IDs nothing cites. Build and test, unless the new commits of the base change none of the files of the branch. Repeat until the fast-forward succeeds. |
| Remove the worktree of the session | If `git -C <path> status --porcelain` shows tracked changes, stop and report them. If it shows untracked files, ask the user what to do with them. Then `git worktree remove -f -f <path>`. Do not remove the worktree of another session. |
| Rename or delete a branch (`could not lock config file`) | `git branch -m <old> <new>`, `git branch -d <branch>` |