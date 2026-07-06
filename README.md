<div align="center">

# python-touchdesigner-starter

[![Python](https://img.shields.io/badge/python-3.11.10-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![uv](https://img.shields.io/badge/-uv-DE5FE9?logo=uv&labelColor=555)](https://github.com/astral-sh/uv)
[![prek](https://img.shields.io/badge/-prek-F54327?logo=prek&labelColor=555)](https://github.com/j178/prek)
[![Ruff](https://img.shields.io/badge/-ruff-D7FF64?logo=ruff&labelColor=555)](https://github.com/astral-sh/ruff)
[![Renovate](https://img.shields.io/badge/-renovate-308BE3?logo=renovate&labelColor=555)](https://github.com/renovatebot/renovate)

[![Git Hooks](https://img.shields.io/github/actions/workflow/status/ulgens/python_touchdesigner_starter/git-hooks.yml?logo=github&label=Git%20Hooks)](https://github.com/ulgens/python_touchdesigner_starter/actions/workflows/git-hooks.yml)

</div>

The base Python env for TouchDesigner-integrated Python projects

## Required tools
- [Copier](https://copier.readthedocs.io/) >= 9.0.0
- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- [prek](https://prek.j178.dev/installation/)

## Contribution
- Install git hooks with `prek install` and ensure your changes pass the checks before creating a pull request.
  - After `prek install`, git hooks will be automatically run while committing. To manually run the checks, use `prek run`.

## Updating the project template

This project was generated from a [Copier](https://copier.readthedocs.io/) template. To pull in the latest changes from the template:

```bash
copier update --trust
```

Resolve any conflicts if prompted. See the [python-anything](https://github.com/ulgens/python-anything) repository for template changelog and details.
