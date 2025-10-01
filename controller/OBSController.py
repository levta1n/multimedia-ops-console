from PySide6.QtWidgets import QApplication
from process.OBSProcess import run_OBS, quit_OBS, is_obs_running


class OBSControl:
    def __init__(self, button):
        self.button = button
        self.status = False
        self.button.clicked.connect(self.toggle_handler)

    def toggle_handler(self):
        if not self.status:
            self.button.setText("Starting OBS...")
            QApplication.processEvents()
            run_OBS()
            self.status = True
            self.button.setText("OBS Jalan")
        else:
            self.button.setText("Disabling OBS...")
            QApplication.processEvents()
            quit_OBS()
            self.status = False
            self.button.setText("Start OBS")

    def process_check(self):
        if self.status and not is_obs_running():
            self.status = False
            self.button.setText("Start OBS")

    def quit_process(self):
        if self.status:
            quit_OBS()
            self.status = False
            self.button.setText("Start OBS")

    def start_process(self):
        if run_OBS():
            self.status = True
            self.button.setText("OBS Jalan")
        else:
            self.status = False
            self.button.setText("Start OBS")
