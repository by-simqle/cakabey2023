from PyQt5.QtGui import QImage, QPixmap
import cv2

class ShapeDetector:
    def init(self, video_path):
        self.video_path = video_path
    def detect_edges(self, frame):
        # Resmi griye dönüştür
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Kenarları tespit etmek için Canny kenar algılama yöntemini uygula
        edges = cv2.Canny(gray, 50, 150)

        return edges

    def detect_shapes(self):
        # Videoyu yükle
        cap = cv2.VideoCapture(self.video_path)

        while True:
            # Videodan bir frame oku
            ret, frame = cap.read()

            if ret:
                # Kenarları tespit et
                edges = self.detect_edges(frame)

                # Kenarları QPixmap'e dönüştür
                qt_img = QPixmap.fromImage(QImage(edges.data, edges.shape[1], edges.shape[0], QImage.Format_Grayscale8))

                # QPixmap'i return et
                return qt_img

            else:
                # Videonun sonuna gelindi, işlemi bitir
                break

        # Kullanılan kaynakları serbest bırak
        cap.release()
        cv2.destroyAllWindows()