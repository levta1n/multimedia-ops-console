from PySide6.QtWidgets import QApplication
from process.VirtualDisplayDriver import virtualDisplayEnable, virtualDisplayDisable


class VirtualDisplayController:
    def __init__(self, button):
        self.button = button
        self.status = False
        self.button.clicked.connect(self.toggle_handler)

    def toggle_handler(self):
        if not self.status:
            self.button.setText("Starting Virtual Display...")
            QApplication.processEvents()
            virtualDisplayEnable()
            self.status = True
            self.button.setText("Virtual Display Jalan")
        else:
            self.button.setText("Disabling Virtual Display...")
            QApplication.processEvents()
            virtualDisplayDisable()
            self.status = False
            self.button.setText("Virtual Display")

    def quit_process(self):
        if self.status:
            virtualDisplayDisable()
            self.status = False
            self.button.setText("Virtual Display")

    def start_process(self):
        virtualDisplayEnable()
        self.status = True
        self.button.setText("Virtual Display Jalan")
