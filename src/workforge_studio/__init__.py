"""Launch the WorkForge Studio desktop window."""

import sys
from pathlib import Path

from PySide6.QtWidgets import (
    QApplication,
    QFileDialog,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)
from workforge.config import load_workspace_config
from workforge.providers.registry import describe_destination
from yaml import YAMLError


class StudioWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("WorkForge Studio")
        self.resize(960, 600)

        inputs = QWidget()
        form = QFormLayout(inputs)
        form.setContentsMargins(24, 24, 24, 24)
        self.workspace_path, self.workspace_error = self._add_input(
            form, "GitHub workspace", "Choose workspace…", self._select_workspace
        )
        self.markdown_path, self.markdown_error = self._add_input(
            form, "Markdown file", "Choose Markdown…", self._select_markdown
        )
        self.setCentralWidget(inputs)

    def _add_input(self, form, name, button_text, select):
        path = QLineEdit()
        path.setReadOnly(True)
        path.setAccessibleName(name)
        button = QPushButton(button_text)
        button.clicked.connect(select)

        row = QHBoxLayout()
        row.addWidget(path, 1)
        row.addWidget(button)
        error = QLabel()
        error.setWordWrap(True)
        error.hide()
        field = QVBoxLayout()
        field.addLayout(row)
        field.addWidget(error)
        label = QLabel(name)
        label.setBuddy(path)
        form.addRow(label, field)
        return path, error

    def _select_workspace(self):
        selected = QFileDialog.getExistingDirectory(
            self, "Select a GitHub workspace", self.workspace_path.text()
        )
        if not selected:
            return
        path = Path(selected)
        self.workspace_path.clear()
        try:
            config = load_workspace_config(path)
            if config.default_provider != "github":
                raise ValueError("Select a workspace whose default provider is GitHub.")
            describe_destination("github", config.providers.get("github", {}))
        except FileNotFoundError:
            message = "Select the directory containing workforge.yaml."
        except (OSError, ValueError, YAMLError):
            message = (
                "The workspace must have a readable workforge.yaml with a GitHub "
                "default provider, repository and project number."
            )
        else:
            self.workspace_path.setText(str(path))
            message = ""
        self.workspace_error.setText(message)
        self.workspace_error.setVisible(bool(message))

    def _select_markdown(self):
        selected, _ = QFileDialog.getOpenFileName(
            self, "Select a Markdown file", self.markdown_path.text(), "Markdown files (*.md *.markdown)"
        )
        if not selected:
            return
        path = Path(selected)
        self.markdown_path.clear()
        if path.suffix.lower() not in {".md", ".markdown"}:
            message = "Select a .md or .markdown file."
        else:
            try:
                path.read_text(encoding="utf-8")
            except UnicodeError:
                message = "Save the Markdown file as UTF-8 and select it again."
            except OSError:
                message = "Could not read the Markdown file. Check that it exists and is readable."
            else:
                self.markdown_path.setText(str(path))
                message = ""
        self.markdown_error.setText(message)
        self.markdown_error.setVisible(bool(message))


def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("WorkForge Studio")

    window = StudioWindow()
    window.show()

    return app.exec()
