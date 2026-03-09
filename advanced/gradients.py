import cv2 as cv
import numpy as np

img = cv.imread('photos/park.jpg')
cv.imshow('Photo', img)

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('Gray', gray)

# Laplacian
lap = cv.Laplacian(gray, cv.CV_64F)
lap = np.uint8(np.absolute(lap))
cv.imshow('Laplacian', lap)

# Sobel
sobelx = cv.Sobel(gray, cv.CV_64F, 1, 0)
sobely = cv.Sobel(gray, cv.CV_64F, 0, 1)
cv.imshow('SobelX', sobelx)
cv.imshow('SobelY', sobely)

sobel = cv.bitwise_or(sobelx, sobely) # wrong way
sobel_m = cv.magnitude(sobelx, sobely)
sobel_m = cv.convertScaleAbs(sobel_m) # normalizing the magnitude vector
cv.imshow('Sobel', sobel)
cv.imshow('Sobel Magnitude', sobel_m)

# when using solbel gradient, you should join the horizontal and vertical intensity
# the right way to do this is magnifying each intensity
# maintaining the true strength of the edges and physical information

canny = cv.Canny(gray, 125, 175)
cv.imshow('Canny', canny)

cv.waitKey(0)