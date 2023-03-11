import cv2
import numpy as np

# Kırmızı rengin HSV değerlerini tanımlayın
kirmizi_alt = np.array([0, 100, 100])
kirmizi_ust = np.array([10, 255, 255])

# Kamera bağlantısını başlatın
kamera = cv2.VideoCapture(0)

while True:
    # Kameradan bir görüntü alın
    ret, frame = kamera.read()

    # Görüntüyü HSV renk uzayına dönüştürün
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Kırmızı pikselleri belirleyin
    kirmizi_maskesi = cv2.inRange(hsv, kirmizi_alt, kirmizi_ust)

    # Görüntüyü maskeleyin, yani sadece kırmızı pikselleri içeren bölgeyi alın
    kirmizi_bolge = cv2.bitwise_and(frame, frame, mask=kirmizi_maskesi)

    # Kırmızı bölgeleri bulun
    gray = cv2.cvtColor(kirmizi_bolge, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    circles = cv2.HoughCircles(blur, cv2.HOUGH_GRADIENT, 1, 20, param1=50, param2=30, minRadius=0, maxRadius=0)

    # Tüm yuvarlakları çizdirin
    if circles is not None:
        circles = np.round(circles[0, :]).astype("int")
        for (x, y, r) in circles:
            cv2.circle(frame, (x, y), r, (0, 255, 0), 2)

    # Görüntüyü gösterin
    cv2.imshow("Kırmızı Yuvarlaklar", frame)

    # 'q' tuşuna basarak çıkış yapın
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Kamera bağlantısını serbest bırakın ve tüm pencereleri kapatın
kamera.release()
cv2.destroyAllWindows()
