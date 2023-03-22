from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QImage, QPixmap
from PyQt5.QtWidgets import QApplication, QLabel, QVBoxLayout, QWidget, QTextEdit, QProgressBar

import time
import pygame

from gyro import Sensor
from gauges import CustomGauge
from camera import VideoThread

connect_data = Sensor(test=True)
read_data = connect_data.read_data()

pygame.init()
pygame.joystick.init()

x_offset = 0
y_offset = 0


class MyApp(QWidget):
    def __init__(self):
        super().__init__()
        self.timer, self.gamepad, self.text, self.gauge2, self.gauge1, self.y_offset, \
            self.x_offset, self.val, self.progress, self.title_label = [None] * 10
        self.video_thread = VideoThread()
        self.initui()

    def initui(self):
        # Layout
        layout = QVBoxLayout()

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
        layout.addWidget(self.gauge1)

        self.gauge2 = CustomGauge(-180, 180)
        layout.addWidget(self.gauge2)

        # QTextEdit
        self.text = QTextEdit("NaN")
        self.text.setReadOnly(True)
        self.text.setStyleSheet("background-color: black; color: #33ff33; font-family: Consolas")
        self.text.setAlignment(Qt.AlignRight | Qt.AlignBottom)
        layout.addWidget(self.text)

        if pygame.joystick.get_count() == 0:
            self.text.append("No gamepad detected")
            return

        self.gamepad = pygame.joystick.Joystick(0)
        self.gamepad.init()

        self.label = QLabel()
        self.label.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        self.video_thread.change_pixmap_signal.connect(self.update_image)
        self.video_thread.start()

        # QTimer
        self.timer = QTimer()

        self.timer.timeout.connect(self.update_gauges)
        self.timer.start(10)

        self.progress.hide()

    def update_image(self, cv_img):
        """VideoThread tarafından gönderilen görüntüyü QLabel'da göstermek için kullanılan metod"""
        qt_img = self.convert_cv_qt(cv_img)
        self.label.setPixmap(qt_img)

    @staticmethod
    def convert_cv_qt(cv_img):
        """OpenCV görüntüsünü QImage'e dönüştürür."""
        height, width, channel = cv_img.shape
        bytes_per_line = 3 * width
        qt_img = QImage(cv_img.data, width, height, bytes_per_line, QImage.Format_RGB888)
        return QPixmap.fromImage(qt_img)

    def update_gauges(self):
        pygame.event.pump()

        axes = [round(self.gamepad.get_axis(i), 2) for i in range(self.gamepad.get_numaxes())]
        buttons = [self.gamepad.get_button(i) for i in range(self.gamepad.get_numbuttons())]
        hats = [self.gamepad.get_hat(i) for i in range(self.gamepad.get_numhats())]

        x_raw, y_raw = read_data
        x = round(self.x_offset - x_raw, 3)
        y = round(self.y_offset - y_raw, 3)
        self.gauge1.set_value(x)
        self.gauge2.set_value(y)
        self.text.setText(f"""
            X Raw Data: {x_raw}\t\tAxes: {axes}\n
            Y Raw Data: {y_raw}\t\tButtons: {buttons}\n
            X Offset: {self.x_offset}\t\tHats: {hats}\n
            Y Offset: {self.y_offset}\n
            X Data: {x}\n
            Y Data: {y}
        """)
