from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QFileDialog, QPushButton

from workforge_studio import StudioWindow, main


def test_main_shows_window_and_exits_when_closed(monkeypatch):
    exec_loop = QApplication.exec
    titles = []

    def inspect_window(app):
        windows = [window for window in app.topLevelWidgets() if window.isVisible()]
        assert len(windows) == 1
        window = windows[0]
        titles.append(window.windowTitle())
        QTimer.singleShot(0, window.close)
        return exec_loop()

    monkeypatch.setattr(QApplication, "exec", inspect_window)

    assert main() == 0
    assert titles == ["WorkForge Studio"]



def test_select_inputs_from_paths_with_spaces_and_accents(monkeypatch, tmp_path):
    app = QApplication.instance() or QApplication([])
    window = StudioWindow()
    workspace = tmp_path / "Espacio café"
    workspace.mkdir()
    config = workspace / "workforge.yaml"
    config.write_text(
        "name: studio\ndefault_provider: github\nproviders:\n"
        "  github: {owner: example, repository: studio, project_number: 5}\n",
        encoding="utf-8",
    )
    markdown = tmp_path / "Plan de revisión.md"
    markdown.write_text("# Revisión\n", encoding="utf-8")
    workspace_button, markdown_button = window.findChildren(QPushButton)
    assert workspace_button.text() == "Choose workspace…"
    assert markdown_button.text() == "Choose Markdown…"

    directory_result = str(workspace)
    file_result = str(markdown)
    monkeypatch.setattr(QFileDialog, "getExistingDirectory", lambda *args: directory_result)
    monkeypatch.setattr(QFileDialog, "getOpenFileName", lambda *args: (file_result, ""))

    workspace_button.click()
    markdown_button.click()
    assert window.workspace_path.text() == str(workspace)
    assert window.markdown_path.text() == str(markdown)
    assert not window.workspace_error.text()
    assert not window.markdown_error.text()

    directory_result = file_result = ""
    workspace_button.click()
    markdown_button.click()
    assert window.workspace_path.text() == str(workspace)
    assert window.markdown_path.text() == str(markdown)

    directory_result = str(tmp_path)
    workspace_button.click()
    assert not window.workspace_path.text()
    assert "workforge.yaml" in window.workspace_error.text()
    assert window.markdown_path.text() == str(markdown)

    directory_result = str(workspace)
    config.write_text("name: studio\ndefault_provider: jira\n", encoding="utf-8")
    workspace_button.click()
    assert not window.workspace_path.text()
    assert "GitHub default provider" in window.workspace_error.text()

    config.write_text("providers: [", encoding="utf-8")
    workspace_button.click()
    assert not window.workspace_path.text()
    assert "readable workforge.yaml" in window.workspace_error.text()

    invalid_file = tmp_path / "Plan inválido.md"
    invalid_file.write_bytes(b"\xff")
    file_result = str(invalid_file)
    markdown_button.click()
    assert not window.markdown_path.text()
    assert "UTF-8" in window.markdown_error.text()

    file_result = str(tmp_path / "text.txt")
    markdown_button.click()
    assert ".md or .markdown" in window.markdown_error.text()

    file_result = str(markdown)
    markdown_button.click()
    assert window.markdown_path.text() == str(markdown)
    assert not window.markdown_error.text()
    window.close()
    app.processEvents()
