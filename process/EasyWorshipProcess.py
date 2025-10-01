# Dependency Import
import subprocess
import os
from PySide6.QtWidgets import QMessageBox


# Open Easy Worship
def run_EW():
    EW_path = r"D:\Program\Easyworship 6"
    excute = r"Easyworship.exe"

    os.chdir(EW_path)
    return subprocess.Popen(excute, shell=True)


# End Task/Quit Easy Worship
def quit_EW(_=None):
    try:
        subprocess.run(
            ["taskkill", "/im", "Easyworship.exe"], check=True
        )  # Closing process/task from task manager (same action when using end task)
    except subprocess.CalledProcessError as e:
        QMessageBox.warning(
            None, "Gagal Menutup Easy Worship", f"Gagal menutup Easy Worship:\n{e}"
        )
