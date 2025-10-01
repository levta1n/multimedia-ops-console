# Dependency Import
import subprocess
import os
from PySide6.QtWidgets import QMessageBox


# Open Streamlabs
def run_streamLabs():
    sLab_path = (
        r"C:\Program Files\Streamlabs OBS"  # Path to Streamlabs installation folder
    )
    excute = r"Streamlabs OBS.exe"  # Running application .exe

    os.chdir(sLab_path)
    return subprocess.Popen(excute, shell=True)


# End Task/Close Streamlabs
def quit_streamLabs(_=None):
    try:
        subprocess.run(
            ["taskkill", "/im", "Streamlabs OBS.exe"], check=True
        )  # Closing process/task from task manager (same action when using end task)
    except subprocess.CalledProcessError as e:
        QMessageBox.warning(
            None, "Gagal Menutup Streamlabs", f"Gagal menutup Streamlabs:\n{e}"
        )
