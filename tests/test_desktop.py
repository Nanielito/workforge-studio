from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication

from workforge_studio import main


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
