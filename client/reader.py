import easyocr
import cv2
import re

def drawBox(image, bbox, text, prob, color=(0,0,255)):
    (top_left, top_right, bottom_right, bottom_left) = bbox
    top_left = tuple(map(int, top_left))
    bottom_right = tuple(map(int, bottom_right))
    bottom_left = tuple(map(int, bottom_left))
    cv2.rectangle(image, top_left, bottom_right, color, 2)
    cv2.putText(image, f'{text} - {prob:.3f}', (bottom_left[0], bottom_left[1] + 12),cv2.FONT_HERSHEY_SIMPLEX, 0.4, color, 1)

def test_image(path, showlayers=False):
    print('Processing image:', path)
    image = cv2.imread(path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]
    #canny = cv2.Canny(thresh, 100, 200)
    final = cv2.cvtColor(thresh, cv2.COLOR_GRAY2BGR)

    print('Performing OCR...')
    result = reader.readtext(final)

    print('Detected text:')
    for (bbox, text, prob) in result:
        print(f'{text} - {prob:.2f}')
        if re.match(r'\b(0[1-9]|[12][0-9]|3[01])([/.])(0[1-9]|1[0-2])\2(\d{2}|\d{4})\b',text):
            drawBox(final, bbox, text, prob, (255,0,0))
        elif prob > 0.75:
            drawBox(final, bbox, text, prob, (0,255,0))
        elif prob > 0.5:
            drawBox(final, bbox, text, prob, (0,255,255))
        else:
            drawBox(final, bbox, text, prob, (0,0,255))

    print('Displaying image...')
    if showlayers:
        cv2.imshow('image',image)
        cv2.imshow('gray',gray)
        cv2.imshow('thresh',thresh)
    cv2.imshow('final',final)
    cv2.waitKey()
    cv2.destroyAllWindows()

if '__main__' == __name__:
    reader = easyocr.Reader(['en'])
    test_image('samples/sample_2.jpg')