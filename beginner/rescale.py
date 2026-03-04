import cv2 as cv
import time

# def rescaleFrame(frame, scale=0.75):
#     # images, videos and live videos
#     width = int(frame.shape[1] * scale)
#     height = int(frame.shape[0] * scale)

#     dimensions = (width, height)

#     return cv.resize(frame, dimensions, interpolation=cv.INTER_AREA)

# Photos
# img = cv.imread('beginner/photos/cat_large.jpg')
# cv.imshow('Photo', img)

# photo_resized = rescaleFrame(img, scale=0.25)
# cv.imshow('Photo Resized', photo_resized)

# Webcam
def changeResolution(capture, width, height):
    # live videos
    capture.set(cv.CAP_PROP_FRAME_WIDTH, width)
    capture.set(cv.CAP_PROP_FRAME_HEIGHT, height)

capture = cv.VideoCapture(0)
changeResolution(capture, 500, 500)

previous_time = 0

while True:
    isTrue, frame = capture.read()

    current_time = time.time()
    # fps calculation
    fps = 1 / (current_time - previous_time)
    previous_time = current_time
    # show the fps
    cv.putText(frame, f'FPS: {int(fps)}', (20, 40), cv.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv.imshow('Webcam', frame)

    # press d -> end the video
    if cv.waitKey(20) & 0xFF == ord('d'):
        break

# Videos
# capture = cv.VideoCapture('beginner/videos/dog.mp4')

# while True:
#     isTrue, frame = capture.read()

#     frame_resized = rescaleFrame(frame)

#     cv.imshow('Video', frame)
#     cv.imshow('Video Resized', frame_resized)

#     # press d -> end the video
#     if cv.waitKey(20) & 0xFF == ord('d'):
#         break

capture.release()
cv.destroyAllWindows()