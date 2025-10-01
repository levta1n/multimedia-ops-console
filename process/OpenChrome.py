# Dependency Import
import subprocess
import os
from PySide6.QtWidgets import QMessageBox


# Open Chrome
def run_chrome():
    chrome_path = r"C:\Program Files (x86)\Google\Chrome\Application"
    excute = r'chrome.exe --profile-directory="Profile 1"'

    os.chdir(chrome_path)

    return subprocess.Popen(excute, shell=True)


# Close Chrome when running
def quit_chrome(_=None):
    try:
        subprocess.run(
            ["taskkill", "/im", "chrome.exe"], check=True
        )  # Closing process/task from task manager (same action when using end task)
    except subprocess.CalledProcessError as e:
        QMessageBox.warning(
            None, "Gagal Menutup Google Chrome", f"Gagal menutup Google Chrome:\n{e}"
        )
