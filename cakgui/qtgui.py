from PyQt5.QtCore import Qt, QTimer, QPoint, QRectF
from PyQt5.QtGui import QFont, QColor, QPainter, QPolygon
from PyQt5.QtWidgets import QApplication, QLabel, QVBoxLayout, QWidget, QTextEdit, QProgressBar

import sys

from cakgyro.gyro import kalibrasyon, read_data

x_offset = 0
y_offset = 0

class CustomGauge(QWidget):
    def __init__(self, min_val=-90, max_val=90):
        super().__init__()

        # Widget boyutunu ayarla
        self.setFixedSize(200, 200)

        # Widget arkaplan rengini ayarla
        self.setAutoFillBackground(True)
        p = self.palette()
        p.setColor(self.backgroundRole(), QColor(0, 0, 0))
        self.setPalette(p)

        # Widget yazı fontunu ayarla
        self.font = QFont('Consolas', 14)

        self.min_val = min_val
        self.max_val = max_val
        self.current_val = 0

    def set_value(self, value):
        self.current_val = value
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        # Çizgi rengini ayarla
        painter.setPen(QColor(51, 255, 51))

        # Çizginin genişliğini ayarla
        painter.setBrush(Qt.NoBrush)
        painter.setPen(QColor(51, 255, 51))
        painter.setFont(self.font)

        # Çizgi çiz
        painter.drawArc(QRectF(10, 10, 180, 180), -45 * 16, 270 * 16)

        # Oku çiz
        painter.save()
        painter.translate(QPoint(100, 100))
        painter.rotate(self.current_val)
        painter.drawPolygon(QPolygon([QPoint(-2, 0), QPoint(0, -85), QPoint(2, 0)]))
        painter.restore()

        # Değer yazısını yaz
        painter.drawText(QRectF(0, 150, 200, 50), Qt.AlignCenter, str(self.current_val))


class MyApp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self, calibrated=False):
        # Layout
        layout = QVBoxLayout()

        self.setLayout(layout)

        # Göstergeler
        self.gauge1 = CustomGauge(-90, 90)
        layout.addWidget(self.gauge1)

        self.gauge2 = CustomGauge(-180, 180)
        layout.addWidget(self.gauge2)

        # Başlık
        self.title_label = QLabel("Cakabey v1.0.3")
        self.title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.title_label)

        # QTextEdit
        self.text = QTextEdit("NaN")
        self.text.setReadOnly(True)
        self.text.setStyleSheet("background-color: black; color: #33ff33; font-family: Consolas")
        self.text.setAlignment(Qt.AlignRight | Qt.AlignBottom)
        layout.addWidget(self.text)

        # QProgressBar
        self.progress_bar = QProgressBar()
        self.progress_bar.setMinimum(0)
        self.progress_bar.setMaximum(100)
        self.progress_bar.setValue(0)
        layout.addWidget(self.progress_bar)

        # QTimer
        self.timer = QTimer()

        self.timer.timeout.connect(self.update_gauges)
        self.timer.start(10)  # 10 ms aralıklarla çağrılacak

        # Kalibrasyon yap
        if not calibrated:
            self.x_offset, self.y_offset, self.loading = kalibrasyon(test=True)
            calibrated = True
        else:
            self.x_offset = 0
            self.y_offset = 0

        # Widget boyutunu ayarla
        self.resize(1280, 640)

    def update_gauges(self):
        # Verileri oku
        x_raw, y_raw = read_data(test=True)
        x = round(self.x_offset - x_raw, 3)
        y = round(self.y_offset - y_raw, 3)
        self.gauge1.set_value(x)
        self.gauge2.set_value(y)
        self.text.setText(f"x raw: {x_raw}\ny raw: {y_raw}\n"
                          f"x offset: {self.x_offset}\ny offset: {self.y_offset}\n"
                          f"x: {x}\ny: {y}")

    def update_progress_bar(self):
        value = 0
        while value < 100:
            # İşlemlerinizi gerçekleştirin
            value += 10
            self.progress_bar.setValue(value)
            time.sleep(1)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MyApp()

    # Widget arkaplan rengini ayarla
    p = window.palette()
    p.setColor(window.backgroundRole(), QColor(0, 0, 0))
    window.setPalette(p)

    window.show()
    sys.exit(app.exec_())