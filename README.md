# WorkForge Studio

WorkForge Studio is a proposed desktop companion for [WorkForge](https://github.com/Nanielito/workforge). Its first milestone brings the GitHub task-update preview from the web prototype to a desktop window.

[English documentation](docs/en/README.md) · [Documentación en español](docs/es/README.md)

## Development launch

With Python 3.11 or later, install Studio into an active virtual environment
and run its desktop entry point.

```text
python -m pip install -e ".[dev]"
workforge-studio
python -m pytest
```

Choose the directory containing `workforge.yaml` for an existing GitHub
workspace, then choose a UTF-8 `.md` or `.markdown` file. Studio validates both
inputs locally. GitHub comparison is tracked in the WorkForge inbox.
