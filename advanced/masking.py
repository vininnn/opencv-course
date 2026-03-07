import cv2 as cv

img = cv.imread('photos/cats.jpg')
cv.imshow('Photo', img)

cv.waitKey(0)