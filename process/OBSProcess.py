# Dependency Import
import subprocess
import os
import psutil
from PySide6.QtWidgets import QMessageBox


# Open OBS
def run_OBS():
    OBS_shortcut = r"C:\Users\Ryzen\Desktop\OBS Studio.lnk"
    try:
        os.startfile(OBS_shortcut)
        return True
    except Exception as e:
        print(f"Gagal menjalankan OBS: {e}")
        return False


# Check if OBS running
def is_obs_running():
    for proc in psutil.process_iter(["name"]):
        if proc.info["name"] and proc.info["name"].lower() == "obs64.exe":
            return True
    return False


# End Task/Close OBS
def quit_OBS():
    try:
        subprocess.run(
            ["taskkill", "/im", "obs64.exe"], check=True
        )  # Closing process/task from task manager (same action when using end task)
    except subprocess.CalledProcessError as e:
        QMessageBox.warning(None, "Gagal Menutup OBS", f"Gagal menutup OBS:\n{e}")
