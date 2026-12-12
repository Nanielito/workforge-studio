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

## Desktop packages

Download the archive for your platform from a successful Desktop CI run and
extract it. Open `WorkForge Studio.app` on macOS or run the executable inside
the extracted directory on Linux or Windows. Keep its bundled files together.
The [platform matrix and distribution notes](docs/en/04-software-architecture.md#desktop-stack-and-distribution)
describe the initial targets and the limits of the development artifacts.

To build a package on your current platform from an active virtual environment:

```text
python -m pip install ".[package]"
python -m PyInstaller --noconfirm --windowed --onedir --name "WorkForge Studio" --osx-bundle-identifier io.github.nanielito.workforge-studio --specpath build src/workforge_studio/__main__.py
```

PyInstaller writes the desktop bundle to `dist/`.
