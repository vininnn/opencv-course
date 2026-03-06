import cv2 as cv
import numpy as np

img = cv.imread('photos/park.jpg')
cv.imshow('Photo', img)

# when split, the image comes in grayscale that represents the pixel intensity
# most dark = less {color} pixel
b,g,r = cv.split(img)

cv.imshow('Blue Grayscale', b)
cv.imshow('Green Grayscale', g)
cv.imshow('Red Grayscale', r)

print(img.shape)
print(b.shape)
print(g.shape)
print(r.shape)

blank = np.zeros(img.shape[:2], dtype='uint8')

blue = cv.merge([b,blank,blank])
cv.imshow('Blue', blue)
green = cv.merge([blank,g,blank])
cv.imshow('Green', green)
red = cv.merge([blank,blank,r])
cv.imshow('Red', red)

# matrix of zeros
zeros = np.zeros_like(b)

bg = cv.merge([b,g,zeros])
cv.imshow('BG', bg)
br = cv.merge([b,zeros,r])
cv.imshow('BR', br)
gr = cv.merge([zeros,g,r])
cv.imshow('GR', gr)

merged = cv.merge([b,g,r])
cv.imshow('Merged', merged)

cv.waitKey(0)