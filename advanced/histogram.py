import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt

img = cv.imread('photos/cats.jpg')
cv.imshow('Photo', img)

# gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
# cv.imshow('Gray', gray)

blank = np.zeros(img.shape[:2], dtype='uint8')
mask = cv.circle(blank, (img.shape[1]//2, img.shape[0]//2), 100, 255, -1)
# masked_gray = cv.bitwise_and(gray, gray, mask=mask)
# cv.imshow('Masked Gray', masked_gray)

# # grayscale historgram
# gray_historgram = cv.calcHist([gray], [0], mask, [256], [0,256])

# plt.figure()
# plt.title('Grayscale Histogram')
# plt.xlabel('Bins')
# plt.ylabel('# of pixels')
# plt.plot(gray_historgram)
# plt.xlim([0,256])
# plt.show()

masked_rgb = cv.bitwise_and(img, img, mask=mask)
cv.imshow('Masked RGB', masked_rgb)

# colour histogram
plt.figure()
plt.title('Colour Histogram')
plt.xlabel('Bins')
plt.ylabel('# of pixels')

colors = ('b', 'g', 'r')
for i, color in enumerate(colors):
    colour_histogram = cv.calcHist([img], [i], mask, [256], [0,256])
    plt.plot(colour_histogram, color = color)
    plt.xlim([0,256])

plt.show()

cv.waitKey(0)