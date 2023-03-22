from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QImage, QPixmap
from PyQt5.QtWidgets import QApplication, QLabel, QWidget, QTextEdit, QProgressBar, QGridLayout

import time
import pygame

from gyro import Sensor
from widgets.gauges import CustomGauge
from widgets.camera import VideoThread
from widgets.joystick import Joystick
from widgets.led import Led

test = True

connect_data = Sensor(test=test)
read_data = connect_data.read_data()

pygame.init()
pygame.joystick.init()

x_offset = 0
y_offset = 0


class MyApp(QWidget):
    def __init__(self):
        super().__init__()
        self.timer, self.gamepad, self.text, self.gauge2, self.gauge1, self.y_offset, self.axes, self.buttons, \
            self.x_offset, self.val, self.progress, self.title_label, self.label, self.hats = [None] * 14

        self.video_thread = VideoThread()

        self.joyui1 = Joystick()
        self.joyui2 = Joystick()

        self.led = Led()

        self.initui()

    def initui(self):
        # Layout
        layout = QGridLayout()

        self.setLayout(layout)

        self.title_label = QLabel("Cakabey v1.0.4")
        self.title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.title_label)

        self.progress = QProgressBar()
        self.progress.setMaximum(15)
        layout.addWidget(self.progress)

        # Widget boyutunu ayarla
        self.resize(1280, 640)

        # Arayüzü göster
        self.show()

        x_max = -180
        x_min = 180
        y_max = -91
        y_min = 91

        self.val = 0

        self.gamepad = None

        for i in range(500):
            data = read_data
            print(data, "\tVerinin Düzgün Akması Bekleniyor...")
            time.sleep(0.001)
            self.progress.setValue(int((i + 1) * self.progress.maximum() / 500))
            QApplication.processEvents()

        for i in range(1000):
            data = read_data
            x_out = data[0]
            y_out = data[1]

            if x_out > x_max:
                x_max = x_out
            if x_out < x_min:
                x_min = x_out
            if y_out > y_max:
                y_max = y_out
            if y_out < y_min:
                y_min = y_out

            time.sleep(0.001)

            # İlerleme çubuğunu güncelle
            self.progress.setValue(int((i + 1) * self.progress.maximum() / 1000))
            QApplication.processEvents()

            # İlerleme çubuğunu güncelle
            if i % 100 == 0:
                QApplication.processEvents()
            else:
                pass

        # Kalibrasyon ayarları
        self.x_offset = (x_max + x_min) / 2
        self.y_offset = (y_max + y_min) / 2

        # Göstergeler
        self.gauge1 = CustomGauge(-90, 90)
        layout.addWidget(self.gauge1, 0, 0)

        self.gauge2 = CustomGauge(-180, 180)
        layout.addWidget(self.gauge2, 1, 0)

        layout.addWidget(self.joyui1, 0, 1)
        layout.addWidget(self.joyui2, 1, 1)

        # QTextEdit
        self.text = QTextEdit("NaN")
        self.text.setReadOnly(True)
        self.text.setStyleSheet("background-color: black; color: #33ff33; font-family: Consolas")
        self.text.setAlignment(Qt.AlignRight | Qt.AlignTop)
        self.text.setFixedSize(600, 200)
        layout.addWidget(self.text, 0, 2, Qt.AlignTop | Qt.AlignRight)

        if test is True:
            pass
        elif pygame.joystick.get_count() == 0:
            self.text.append("No gamepad detected")
            return

        self.gamepad = pygame.joystick.Joystick(0)
        self.gamepad.init()

        self.label = QLabel()
        self.label.setFixedSize(320, 240)
        self.video_thread.change_pixmap_signal.connect(self.update_image)
        self.video_thread.start()
        layout.addWidget(self.label)

        layout.addWidget(self.led, 1, 2)

        layout.setColumnStretch(0, 1)
        layout.setColumnStretch(1, 2)
        layout.setRowStretch(0, 1)
        layout.setRowStretch(1, 2)

        self.timer = QTimer()

        self.timer.timeout.connect(self.update_gauges)
        self.timer.timeout.connect(self.update_joystick)

        self.timer.start(10)

        self.progress.hide()

    def update_image(self, cv_img):
        qt_img = self.convert_cv_qt(cv_img)
        self.label.setPixmap(qt_img)

    @staticmethod
    def convert_cv_qt(cv_img):
        height, width, channel = cv_img.shape
        bytes_per_line = 3 * width
        qt_img = QImage(cv_img.data, width, height, bytes_per_line, QImage.Format_RGB888)
        return QPixmap.fromImage(qt_img)

    def update_gauges(self):
        pygame.event.pump()
        self.axes = [round(self.gamepad.get_axis(i), 2) for i in range(self.gamepad.get_numaxes())]
        self.buttons = [self.gamepad.get_button(i) for i in range(self.gamepad.get_numbuttons())]
        self.hats = [self.gamepad.get_hat(i) for i in range(self.gamepad.get_numhats())]

        x_raw, y_raw = read_data
        x = round(self.x_offset - x_raw, 3)
        y = round(self.y_offset - y_raw, 3)
        self.gauge1.set_value(x)
        self.gauge2.set_value(y)
        self.text.setText(f"""
            X Raw Data: {x_raw}\t\tAxes: {self.axes}\n
            Y Raw Data: {y_raw}\t\tButtons: {self.buttons}\n
            X Offset: {self.x_offset}\t\tHats: {self.hats}\n
            Y Offset: {self.y_offset}\n
            X Data: {x}\n
            Y Data: {y}
        """)

    def update_joystick(self):
        self.joyui1.set_value(self.axes[0], self.axes[1])
        self.joyui2.set_value(self.axes[3], self.axes[4])
        self.led.set_value(self.buttons[0])
