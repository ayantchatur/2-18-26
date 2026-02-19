import cv2
img = cv2.imread("flame.png") #load the image

# cv2.IMREAD_COLOR(1)
# cv2.IMREAD_GRAYSCALE(0)
# cv2.IMREAD_UNCHANGED(-1)

cv2.imshow('We carry the flame', img)
cv2.waitKey(0)
cv2.destroyAllWindows()
# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

img = cv2.imread("flame.png", 0)
cv2.imshow('We carry the black and white flame', img)
cv2.imwrite("flameblackandwhite.png", img)
cv2.waitKey(delay = 5000)
cv2.destroyAllWindows()