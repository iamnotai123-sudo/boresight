# Contributing

Issues and pull requests are welcome. Calculation or classification problems belong in the [openbore](https://github.com/iamnotai123-sudo/openbore) repository. Use this one for app and interface issues.

Before opening a pull request, run `ruff check .` and `pytest -q`. By contributing you confirm you have the right to submit your work, that it may be distributed under AGPL-3.0-or-later, and that the maintainer may relicense the project in the future.

## Updating openbore

`requirements.txt` pins openbore to a release tag. Dependabot does not track git URLs, so when openbore publishes a new release, change the tag in `requirements.txt` by hand, run `pytest -q`, and open a pull request.
