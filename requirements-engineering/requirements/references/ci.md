# CI check

This GitHub Actions workflow is optional. It runs `check-requirements.py` on pull requests to
`main`. It downloads the script from the skills repository at a pinned commit SHA. The project
keeps no copy of the script. To upgrade, change the SHA in an explicit commit.

Save the workflow as `.github/workflows/requirements.yml`. Replace `<commit-sha>` with a full
commit SHA of `casparderksen/skills`.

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

The script needs Python 3.9 or later and no packages. The step fails when the script exits with a
non-zero code.
