# Importing Dependency Library to interact with OS (this case using Windows)
import sys

# Import functions
from process.VirtualDisplayDriver import virtualDisplayEnable, virtualDisplayDisable
from process.StreamlabsProcess import run_streamLabs, quit_streamLabs
from process.EasyWorshipProcess import run_EW, quit_EW
from process.OBSProcess import run_OBS, quit_OBS, is_obs_running
from process.OpenChrome import run_chrome, quit_chrome

# Import Controller
from controller.Controller import UIController
from controller.VirtualDisplayController import VirtualDisplayController
from controller.OBSController import OBSControl

# Importing GUI Library Using PyQt/PySide6
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QPushButton,
    QGridLayout,
    QMessageBox,
)
from PySide6.QtCore import QTimer
from PySide6.QtGui import QIcon


# PySide6 Main
class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Mulmed Livestream Controller")
        self.setFixedSize(500, 300)

        # Widgets
        # Virtual Display Button
        self.button_virtualDisplay = QPushButton("Virtual Display")
        self.virtual_display = VirtualDisplayController(self.button_virtualDisplay)

        # Apps Button
        # Streamlabs
        self.streamlabsButton = QPushButton("Start Streamlabs")
        self.streamlabs = UIController(
            process_name="Streamlabs",
            run_func=run_streamLabs,
            quit_func=quit_streamLabs,
            button=self.streamlabsButton,
            run_status="Streamlabs Jalan",
            default_label="Start Streamlabs",
        )

        # Easy Worship
        self.EW_button = QPushButton("Start Easy Worship")
        self.EasyWorship = UIController(
            process_name="Easy Worship",
            run_func=run_EW,
            quit_func=quit_EW,
            button=self.EW_button,
            run_status="Easy Worship Jalan",
            default_label="Start Easy Worship",
        )

        # OBS
        self.OBS_button = QPushButton("Start OBS")
        self.OBS = OBSControl(self.OBS_button)

        # Chrome
        self.chrome_button = QPushButton("Open Chrome New Window")
        self.gChrome = UIController(
            process_name="Google Chrome",
            run_func=run_chrome,
            quit_func=quit_chrome,
            button=self.chrome_button,
            run_status="Chrome Jalan",
            default_label="Open Chrome New Window",
        )

        # Restart All
        self.restart_button = QPushButton("Start/Restart All")
        self.restart_button.clicked.connect(self.restart_all_handler)

        # Layout
        buttons = [
            self.restart_button,
            self.button_virtualDisplay,
            self.EW_button,
            self.streamlabsButton,
            self.OBS_button,
            self.chrome_button,
        ]

        grid_layout = QGridLayout()
        max_col = 2

        for idx, button in enumerate(buttons):
            row = idx // max_col
            col = idx % max_col

            button.setFixedSize(200, 50)
            grid_layout.addWidget(button, row, col)

        self.setLayout(grid_layout)

        self.timer = QTimer()
        self.timer.setInterval(1000)
        self.timer.timeout.connect(self.streamlabs.check_process)
        self.timer.timeout.connect(self.EasyWorship.check_process)
        self.timer.timeout.connect(self.OBS.process_check)
        self.timer.timeout.connect(self.gChrome.check_process)
        self.timer.start()

    # Event Handler
    def restart_all_handler(self):
        self.restart_button.setText("Starting...")
        QApplication.processEvents()

        # Close All Running Processes
        self.streamlabs.quit_process()
        self.EasyWorship.quit_process()
        self.gChrome.quit_process()
        self.OBS.quit_process()
        self.virtual_display.quit_process()

        # Wait All Process to be Closed
        QTimer.singleShot(2000, self.start_all_apps)

    # Reopen Processes
    def start_all_apps(self):
        # Start Virtual Display
        self.virtual_display.start_process()

        # Start Easy Worship
        self.EasyWorship.start_process()

        # Start Streamlabs
        self.streamlabs.start_process()

        # Start OBS
        self.OBS.start_process()

        # Start Chrome
        self.gChrome.start_process()

        self.restart_button.setText("Restart All")

    # Handle User Behavior Closing App
    def closeEvent(self, event):
        active_process = []
        if self.virtual_display.status:
            active_process.append("Virtual Display")
        if self.streamlabs.status:
            active_process.append("Streamlabs")
        if self.OBS.status:
            active_process.append("OBS")
        if self.EasyWorship.status:
            active_process.append("Easy Worship")
        if self.gChrome.status:
            active_process.append("Chrome")
        if active_process:
            process_str = "\n".join(f"- {p}" for p in active_process)
            reply = QMessageBox.question(
                self,
                "Warning !",
                f"Ada aplikasi yang masih aktif:\n\n{process_str}\n\nApakah kamu yakin close semua dan keluar?",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No,
            )

            if reply != QMessageBox.Yes:
                event.ignore()
                return

            # Force Close All Active Apps due to Main App Close
            self.EasyWorship.quit_process()
            self.streamlabs.quit_process()
            self.OBS.quit_process()
            self.gChrome.quit_process()
            self.virtual_display.quit_process()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon("assets/icon/code256px.png"))
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
