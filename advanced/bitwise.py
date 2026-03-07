import cv2 as cv
import numpy as np

blank = np.zeros((400,400), dtype='uint8')

rectangle = cv.rectangle(blank.copy(), (30,30), (370,370), 255, -1)
circle = cv.circle(blank.copy(), (200,200), 200, 255, -1)

cv.imshow('Rectangle', rectangle)
cv.imshow('Circle', circle)

# bitwise AND
bitwsise_and = cv.bitwise_and(rectangle, circle)
cv.imshow('Bitwise AND', bitwsise_and)

# bitwise OR
bitwsise_or = cv.bitwise_or(rectangle, circle)
cv.imshow('Bitwise OR', bitwsise_or)

# bitwise XOR
bitwsise_xor = cv.bitwise_xor(rectangle, circle)
cv.imshow('Bitwise XOR', bitwsise_xor)

# bitwise NOT
bitwsise_not = cv.bitwise_not(rectangle)
cv.imshow('NOT Rectangle', bitwsise_not)
bitwsise_not = cv.bitwise_not(circle)
cv.imshow('NOT Circle', bitwsise_not)

# you also can make other bitwise operations like NOR and NAND by mescling AND, OR and NOT results
# they work per pixel and per channel, applying logical operations to the binary values of each color channel (B, G, R)

cv.waitKey(0)