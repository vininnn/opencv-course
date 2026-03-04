import cv2 as cv

img = cv.imread('beginner/photos/park.jpg')

cv.imshow('Photo', img)

# converting to grayscale
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('Gray', gray)

# blur
blur = cv.GaussianBlur(img, (7,7), cv.BORDER_DEFAULT)
cv.imshow('Blur', blur)

# edge cascade
canny = cv.Canny(img, 125, 175)
cv.imshow('Canny Edges', canny)

# resize
resized = cv.resize(blur, (500,500))
cv.imshow('Resize', resized)

# dilating
dilated = cv.dilate(resized, (7,7), iterations=5)
cv.imshow('Dilated', dilated)

# eroding
eroded = cv.erode(resized, (7,7), iterations=5)
cv.imshow('Eroded', eroded)

# cropping
cropped = img[0:600, 200:400]
cv.imshow('Cropped', cropped)


cv.waitKey(0)