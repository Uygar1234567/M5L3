import cv2

# Fotoğrafı oku
img = cv2.imread('image.jpg')

# Eğer img None değilse (dosya okunduysa)
if img is not None:
    # img.shape bize (yükseklik, genişlik, kanal sayısı) döner
    height, width, channels = img.shape
    print(f"Genişlik: {width}")
    print(f"Yükseklik: {height}")
    print(f"Kanal sayısı: {channels}")
else:
    print("Resim dosyası bulunamadı veya okunamadı.")