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

The current development build opens the main window. Input selection and GitHub
comparison are tracked in the WorkForge inbox.
