import sys
import pygame
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import QApplication, QMainWindow, QPlainTextEdit


class GamepadReader(QMainWindow):
    def __init__(self):
        super().__init__()

        self.gamepad = None

        self.output = QPlainTextEdit(self)
        self.output.setFont(QFont("Courier New"))
        self.setCentralWidget(self.output)

        self.initialize_gamepad()

    def initialize_gamepad(self):
        pygame.init()
        pygame.joystick.init()

        if pygame.joystick.get_count() == 0:
            self.output.appendPlainText("No gamepad detected")
            return

        self.gamepad = pygame.joystick.Joystick(0)
        self.gamepad.init()

        timer = QTimer(self)
        timer.timeout.connect(self.update_gamepad_data)
        timer.start(50)

    def update_gamepad_data(self):
        pygame.event.pump()

        axes = [round(self.gamepad.get_axis(i), 2) for i in range(self.gamepad.get_numaxes())]
        buttons = [self.gamepad.get_button(i) for i in range(self.gamepad.get_numbuttons())]
        hats = [self.gamepad.get_hat(i) for i in range(self.gamepad.get_numhats())]

        data = f"Axes: {axes}\nButtons: {buttons}\nHats: {hats}\n"
        self.output.setPlainText(data)

    def closeEvent(self, event):
        if self.gamepad:
            self.gamepad.quit()

        event.accept()


if __name__ == "__main__":
    app = QApplication([])
    window = GamepadReader()
    window.show()
    app.exec_()
