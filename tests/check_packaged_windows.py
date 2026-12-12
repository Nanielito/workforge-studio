"""Exercise the native selectors in the archived Windows executable."""

import subprocess
import sys
import tarfile
from pathlib import Path
from tempfile import TemporaryDirectory

from pywinauto import Desktop, keyboard
from pywinauto.timings import wait_until


def select_path(window, button, title, field_index, path):
    dialog = window.child_window(title=title, control_type="Window")
    try:
        window.child_window(title_re=button, control_type="Button").wait("ready", timeout=15).click_input()
        dialog.wait("ready", timeout=15)
        if path.is_dir():
            filename = dialog.child_window(auto_id="1152", control_type="Edit")
        else:
            filename = dialog.child_window(auto_id="1148").child_window(control_type="Edit")
        filename.wait("ready", timeout=10).set_focus()
        keyboard.send_keys("^a")
        keyboard.send_keys(str(path), with_spaces=True)
        keyboard.send_keys("{ENTER}")
        dialog.wait_not("visible", timeout=15)
        displayed = window.child_window(
            auto_id="QApplication.StudioWindow.QWidget.QLineEdit",
            control_type="Edit", found_index=field_index,
        ).wait("exists", timeout=10)
        wait_until(10, 0.2, lambda: Path(displayed.get_value()) == path)
        print(f"{title}: {displayed.get_value()}", flush=True)
    except Exception:
        if dialog.exists(timeout=1):
            dialog.print_control_identifiers(depth=6)
        window.print_control_identifiers(depth=4)
        raise


def main(archive):
    with TemporaryDirectory(prefix="studio-windows-") as temp:
        root = Path(temp)
        with tarfile.open(archive) as bundle:
            bundle.extractall(root, filter="data")
        executable = root / "WorkForge Studio" / "WorkForge Studio.exe"
        inputs = root / "Área de revisión"
        workspace = inputs / "Espacio café"
        workspace.mkdir(parents=True)
        (workspace / "workforge.yaml").write_text(
            "name: studio\ndefault_provider: github\nproviders:\n"
            "  github: {owner: example, repository: studio, project_number: 5}\n",
            encoding="utf-8",
        )
        markdown = inputs / "Plan de revisión.md"
        markdown.write_text("# Revisión\n", encoding="utf-8")

        with subprocess.Popen([executable], cwd=inputs) as process:
            try:
                desktop = Desktop(backend="uia")
                window = desktop.window(process=process.pid, title="WorkForge Studio")
                window.wait("ready", timeout=30)
                select_path(
                    window, "^Choose workspace", "Select a GitHub workspace", 0, workspace,
                )
                select_path(
                    window, "^Choose Markdown", "Select a Markdown file", 1, markdown,
                )
            finally:
                if process.poll() is None:
                    process.terminate()
                    process.wait(timeout=10)


if __name__ == "__main__":
    main(sys.argv[1])
