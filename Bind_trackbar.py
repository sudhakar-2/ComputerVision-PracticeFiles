import numpy as np
import cv2 as cv

# Create black image
img = np.zeros((300, 512, 3), np.uint8)

# Create window
cv.namedWindow("Image Window")

def nothing(x):
    pass

# Create trackbars
cv.createTrackbar("Blue",  "Image Window", 0, 255, nothing)
cv.createTrackbar("Green", "Image Window", 0, 255, nothing)
cv.createTrackbar("Red",   "Image Window", 0, 255, nothing)

while True:
    # Get trackbar positions
    b = cv.getTrackbarPos("Blue",  "Image Window")
    g = cv.getTrackbarPos("Green", "Image Window")
    r = cv.getTrackbarPos("Red",   "Image Window")

    # Update image color
    img[:] = [b, g, r]

    cv.imshow("Image Window", img)

    if cv.waitKey(1) & 0xFF == ord('q'):
        break

cv.destroyAllWindows()
