import cv2 as cv

img = cv.imread('photos/cats.jpg')
cv.imshow('Photo', img)

# averaging
average = cv.blur(img, (5,5))
cv.imshow('Average Blur', average)

# Gaussian Blur
gauss = cv.GaussianBlur(img, (5,5), 0)
cv.imshow('Gaussian Blur', gauss)

# median blur
median = cv.medianBlur(img, 5)
cv.imshow('Median Blur', median)

# bilateral
bilateral = cv.bilateralFilter(img, 15, 30, 30)
cv.imshow('Bilateral Blur', bilateral)


cv.waitKey(0)