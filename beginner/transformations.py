import cv2 as cv
import numpy as np

img = cv.imread('beginner/photos/park.jpg')

cv.imshow('Photo', img)

# translation
def translate(img, x, y):
    transMat = np.float32([[1,0,x], [0,1,y]])
    dimensions = (img.shape[1], img.shape[0])
    return cv.warpAffine(img, transMat, dimensions)

#  x -> right
# -x -> left
#  y -> up
# -y -> down

translated = translate(img, -100, 100)
cv.imshow('Translated', translated)

# rotation
def rotate(img, angle, rotationPoint=None):
    (width, height) = img.shape[:2]

    if rotationPoint is None:
        rotationPoint = (width//2, height//2)

    rotationMat = cv.getRotationMatrix2D(rotationPoint, angle, 1.0)
    dimensions = (width, height)
    return cv.warpAffine(img,rotationMat, dimensions)

# flipping
flipped = cv.flip(img, 0)
cv.imshow('Flip', flipped)

#  0 -> vertical flip
#  1 -> horizontal flip
# -1 -> vertical and horizontal flip

# cropping and resizing  also is consider a kindo of transformation

rotated = rotate(img, 30)
cv.imshow('Rotated', rotated)

cv.waitKey(0)