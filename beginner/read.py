import cv2 as cv

# Photos
# img = cv.imread('beginner/photos/cat.jpg')
# this image goes off screen, because its large than the dimensions of the monitor
# img = cv.imread('beginnet/photos/cat_large.jgp')

# cv.imshow('Photo', img)
# cv.waitKey(0)

# Videos
# references a file path
capture = cv.VideoCapture('beginner/videos/cat.mp4')
# references WebCam
# capture = cv.VideoCapture(0)

while True:
    isTrue, frame = capture.read()
    cv.imshow('Video', frame)

    # press d -> end the video
    if cv.waitKey(20) & 0xFF == ord('d'):
        break

capture.release()
cv.destroyAllWindows()
