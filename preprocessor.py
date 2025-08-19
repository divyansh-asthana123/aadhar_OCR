import cv2

def preProcessor(image):
    # THIS IS TO CONVERT IMAGE TO GRAYSCALE FOR EASY PROCESSING
    gmi = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    gmi = cv2.resize(gmi, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    gmi = cv2.medianBlur(gmi, 3)
    _, gmi = cv2.threshold(gmi, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    # gmi = cv2.adaptiveThreshold(gmi, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,cv2.THRESH_BINARY, 11, 2)
# Optionally: deskew, resize, sharpen
    kernel = np.array([[0, -1, 0],[-1, 5,-1], [0, -1, 0]])
    gmi = cv2.filter2D(gmi, -1, kernel)
    # kernel = np.ones((1, 1), np.uint8)
    # gmi = cv2.morphologyEx(gmi, cv2.MORPH_OPEN, kernel)
    # clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
    # gmi = clahe.apply(gmi)

    return gmi
