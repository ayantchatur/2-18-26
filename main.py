import cv2
import numpy as np

image = cv2.imread("flame.png")

if image is None:
    print("Error: Carriable flame not found")
    exit()

cv2.imshow("Original Flame", image)

cv2.imwrite("saved_flame.jpg", image)

gray_image = cv2.imread("saved_flame.jpg", cv2.IMREAD_GRAYSCALE)
cv2.imshow("Grayscale Image", gray_image)

blue, green, red = cv2.split(image)
zeros = np.zeros_like(blue)
cv2.imshow("Blue Flame", cv2.merge([blue,zeros,zeros]))
cv2.imshow("Green Flame", cv2.merge([zeros, green, zeros]))
cv2.imshow("Red Flame", cv2.merge([zeros, zeros, red]))
cv2.waitKey(0)
cv2.destroyAllWindows()