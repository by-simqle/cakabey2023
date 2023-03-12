import cv2


def cam():
    # Kamera bağlantısını başlat
    cap = cv2.VideoCapture(0)

    while True:
        # Kamera görüntüsünü oku
        ret, frame = cap.read()

        # Eğer kamera görüntüsü okunamadıysa çık
        if not ret:
            break

        # Görüntüyü yeniden boyutlandır
        frame = cv2.resize(frame, (200, 200))

        # Görüntüyü BGR'den RGB'ye dönüştür
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Kamerayı kapat
        cap.release()

        # Görüntüyü döndür
        return frame
