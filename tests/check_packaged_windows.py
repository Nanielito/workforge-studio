"""Exercise the native selectors in the archived Windows executable."""

import subprocess
import sys
import tarfile
from pathlib import Path
from tempfile import TemporaryDirectory

from pywinauto import Desktop
from pywinauto.timings import TimeoutError, wait_until


def select_path(window, button, title, field_index, path):
    dialog = window.child_window(title=title, control_type="Window")
    try:
        window.child_window(title_re=button, control_type="Button").wait("ready", timeout=15).click_input()
        dialog.wait("ready", timeout=15)
        if path.is_dir():
            filename = dialog.child_window(auto_id="1152", control_type="Edit")
        else:
            filename = dialog.child_window(title="File name:", control_type="Edit")
            if not filename.exists(timeout=2):
                filename = dialog.child_window(auto_id="1148").child_window(control_type="Edit")
        filename.wait("ready", timeout=10).set_edit_text(str(path))
        assert Path(filename.get_value()) == path
        accept = dialog.child_window(auto_id="1", control_type="Button")
        accept.wait("ready", timeout=10).click_input()
        try:
            dialog.wait_not("visible", timeout=3)
        except TimeoutError:
            if not path.is_dir():
                raise
            # The folder picker can navigate into the typed directory first.
            accept.wait("ready", timeout=10).click_input()
            dialog.wait_not("visible", timeout=10)
        fields = sorted(
            window.descendants(control_type="Edit"),
            key=lambda edit: edit.rectangle().top,
        )
        displayed = fields[field_index]
        wait_until(10, 0.2, lambda: Path(displayed.element_info.name).resolve() == path)
        print(f"{title}: {displayed.element_info.name}", flush=True)
    except Exception:
        print(f"Expected path: {path}", flush=True)
        if dialog.exists(timeout=1):
            dialog.print_control_identifiers(depth=6)
        window.print_control_identifiers(depth=4)
        raise


def main(archive):
    with TemporaryDirectory(prefix="studio-windows-") as temp:
        # The picker returns long Windows paths even when TEMP uses a short alias.
        root = Path(temp).resolve(strict=True)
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
