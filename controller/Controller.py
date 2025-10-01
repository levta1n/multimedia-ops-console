from PySide6.QtWidgets import QApplication


class UIController:
    def __init__(
        self, process_name, run_func, quit_func, button, run_status, default_label
    ):
        self.process_name = process_name
        self.run_func = run_func
        self.quit_func = quit_func
        self.button = button
        self.run_status = run_status
        self.default_label = default_label
        self.process = None
        self.status = False

        self.button.clicked.connect(self.toggle_handler)

    def toggle_handler(self):
        if not self.status:
            self.button.setText(f"Starting {self.process_name}...")
            QApplication.processEvents()
            self.process = self.run_func()
            self.status = True
            self.button.setText(self.run_status)
        else:
            self.button.setText(f"Disabling {self.process_name}...")
            QApplication.processEvents()
            self.quit_func(self.process)
            self.process = None
            self.status = False
            self.button.setText(self.default_label)

    def check_process(self):
        if self.process:
            retcode = self.process.poll()
            if retcode is not None:
                self.status = False
                self.button.setText(self.default_label)
                self.process = None

    def quit_process(self):
        if self.status:
            self.quit_func(self.process)
            self.process = None
            self.status = False
            self.button.setText(self.default_label)

    def start_process(self):
        self.process = self.run_func()
        self.status = True
        self.button.setText(self.run_status)
