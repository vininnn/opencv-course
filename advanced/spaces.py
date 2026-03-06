import cv2 as cv

img = cv.imread('photos/park.jpg')
cv.imshow('Photo', img)

# although the image is in RGB, I decided to  proccess it w BGR

# BGR to grayscale
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('Gray', gray)

# BGR to HSV
hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)
cv.imshow('HSV', hsv)

# RGB to HSV
hsv_rgb = cv.cvtColor(img, cv.COLOR_RGB2HSV)
cv.imshow('HSV RGB', hsv_rgb)

# BGR to L*a*b
lab = cv.cvtColor(img, cv.COLOR_BGR2LAB)
cv.imshow('LAB', lab)

# BGR to RGB
rgb = cv.cvtColor(img, cv.COLOR_BGR2RGB)
cv.imshow('RGB', rgb)

# you can convert all those color spaces each other
# using methods BGR2, HSV2, LAB2, RGB2, GRAY2
# except that you only can transform GRAY to BGR/RGB, but it comes in grayscale, only changing the matrix numbers

# grayscale to HSV
gray_to_bgr = cv.cvtColor(gray, cv.COLOR_GRAY2BGR)
cv.imshow('Gray to BGR', gray_to_bgr)
gray_to_hsv = cv.cvtColor(gray_to_bgr, cv.COLOR_BGR2HSV)
cv.imshow('Gray to HSV', gray_to_hsv)

cv.waitKey(0)