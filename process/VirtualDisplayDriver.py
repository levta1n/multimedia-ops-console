# Dependency Import
import subprocess
from PySide6.QtWidgets import QMessageBox


# Enable Virtual Display Driver
def virtualDisplayEnable(parent=None):
    exe_path = r"D:\Download\usbmmidd_v2\deviceinstaller64.exe"  # Define The location of amyuni virtual display driver
    args = ["enableidd", "1"]  # Command to enable driver or to add more display

    try:
        subprocess.run([exe_path] + args, check=True)
    except subprocess.CalledProcessError as e:
        QMessageBox.critical(
            parent,
            "Gagal Mengaktifkan Virtual Display",
            f"Terjadi kesalahan saat menjalankan Virtual Display:\n{e}",
        )


# Disable Virtual Display Driver
def virtualDisplayDisable(parent=None):
    exe_path = r"D:\Download\usbmmidd_v2\deviceinstaller64.exe"  # Define The location of amyuni virtual display driver
    args = [
        "enableidd",
        "0",
    ]  # Command to disable driver or to close/terminate display(n)

    try:
        subprocess.run([exe_path] + args, check=True)
    except subprocess.CalledProcessError as e:
        QMessageBox.critical(
            parent,
            "Gagal Menonaktifkan Virtual Display",
            f"Terjadi kesalahan saat mematikan Virtual Display:\n{e}",
        )
