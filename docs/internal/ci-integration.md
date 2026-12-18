# CI integration

You can run the checks of the skills in the CI pipeline of your project. This topic describes the
GitHub Actions workflows.

## Requirements traceability check

The `requirements` skill includes `check-requirements.py`. The script reports requirements
without a test, and test tags that name no requirement. For the list of findings, see the
`## Check` section of [`requirements/SKILL.md`](../../requirements-engineering/requirements/SKILL.md).

The following workflow runs the check on pull requests to `main`. The workflow downloads the
script from this repository at a pinned commit SHA, so your project keeps no copy of the script.
The step fails when the script exits with a non-zero code. The script needs Python 3.9 or later
and no packages.

To add the workflow to your project:

1. Save the workflow as `.github/workflows/requirements.yml`.
2. Replace `<commit-sha>` with a full commit SHA of this repository.

```yaml
name: requirements

on:
  pull_request:
    branches: [main]

jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Check requirements traceability
        env:
          CHECK_SHA: <commit-sha>
        run: |
          curl -fsSL -o "$RUNNER_TEMP/check-requirements.py" \
            "https://raw.githubusercontent.com/casparderksen/skills/${CHECK_SHA}/requirements-engineering/requirements/scripts/check-requirements.py"
          python3 "$RUNNER_TEMP/check-requirements.py"
```

To upgrade the script, change the SHA in a separate commit.
