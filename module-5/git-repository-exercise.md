# Git and Repository Exploration Exercise

Tested in Windows PowerShell on 2026-12-08.

## Git installation

- `git --version` returned: **git version 2.55.0.windows.5**
- Git was already installed; no installation was required.

## Repository clone

The FastAPI repository was cloned into:

```text
C:\Users\ctcbl\Documents\fastapi
```

## Repository exploration

### Root of the repository

The root contained **15 files and folders**, including `.git`:

```text
.git
.github
docs
docs_src
fastapi
scripts
tests
.gitignore
.pre-commit-config.yaml
.python-version
CITATION.cff
LICENSE
pyproject.toml
README.md
uv.lock
```

### README

The first line of `README.md` was:

```text
<p align="center">
```

The README begins with a centered FastAPI logo image and briefly describes FastAPI as a high-performance, easy-to-learn framework.

### Documentation

The `docs/` directory contains translations for 13 languages, a `language_names.yml` file, and `missing-translation.md`. Languages include German, English, Spanish, French, Hindi, Japanese, Korean, Portuguese, Russian, Turkish, Ukrainian, Chinese, and Traditional Chinese.

### Git status

Git reported:

```text
On branch master
Your branch is up to date with 'origin/master'.

nothing to commit, working tree clean
```

### Recent commits

The latest 10 commits spanned 2026-12-03 through 2026-12-05. The project is receiving changes **multiple times per day at the moment**, with several commits on both days shown in the log.

## Observation

FastAPI has extensive documentation, including repeated documentation in many languages. Most of the framework's algorithmic implementation is organized under the `fastapi/` directory.

## Cleanup

The cloned repository was removed from `Documents` after exploration with:

```powershell
Remove-Item -Recurse -Force fastapi
```