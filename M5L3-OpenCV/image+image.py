import cv2
import numpy as np

background = cv2.imread('image2.png')
overlay = cv2.imread('overlay2.png') 

x, y = 960, 540
h, w = overlay.shape[:2]

background[y:y+h, x:x+w] = overlay

cv2.imshow('image+image', background)
cv2.waitKey(0)
cv2.destroyAllWindows()