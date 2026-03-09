import cv2 as cv
import numpy as np

img = cv.imread('photos/park.jpg')

cv.imshow('Photo', img)

blank = np.zeros(img.shape, dtype='uint8')
cv.imshow('Blank', blank)

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('Gray', gray)

# Canny algorithm
canny = cv.Canny(img, 125, 175)
cv.imshow('Canny Edges', canny)

# binarize the image
ret, thresh = cv.threshold(gray, 125, 255, cv.THRESH_BINARY)
cv.imshow('Thresh', thresh)

# retrives the contours itself, but also the openCV hierarchie of contours
contours, hierarchies = cv.findContours(canny, cv.RETR_LIST, cv.CHAIN_APPROX_SIMPLE)
print(f'Contours: {len(contours)}')

cv.drawContours(blank, contours, -1, (0,0,255), 1)
cv.imshow('Contours Draw', blank)


cv.waitKey(0)