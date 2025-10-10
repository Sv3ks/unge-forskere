import easyocr
import cv2
import re

def resize_image(image, max_width=1000, max_height=800):
    height, width = image.shape[:2]
    scaling_factor = min(max_width / width, max_height / height, 1)
    new_width = int(width * scaling_factor)
    new_height = int(height * scaling_factor)
    return cv2.resize(image, (new_width, new_height), interpolation=cv2.INTER_AREA)

def drawBox(image, bbox, text, prob, color=(0,0,255)):
    (top_left, top_right, bottom_right, bottom_left) = bbox
    top_left = tuple(map(int, top_left))
    bottom_right = tuple(map(int, bottom_right))
    bottom_left = tuple(map(int, bottom_left))
    cv2.rectangle(image, top_left, bottom_right, color, 2)
    cv2.putText(image, f'{text} - {prob:.3f}', (bottom_left[0], bottom_left[1] + 12),cv2.FONT_HERSHEY_SIMPLEX, 0.4, color, 1)

def preprocess(img):
    # convert to grayscale, denoise, increase contrast, adaptive threshold
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    # optional: resize to improve OCR
    scale = max(1, 800 / max(img.shape[0], img.shape[1]))
    if scale != 1:
        gray = cv2.resize(gray, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC)
    blur = cv2.GaussianBlur(gray, (3,3), 0)
    th = cv2.adaptiveThreshold(blur, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)
    return th



def test_image(path, showlayers=False):
    print('Processing image:', path)
    image = cv2.imread(path)
    #gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    #thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)[1]
    #canny = cv2.Canny(gray, 100, 200)
    final = preprocess(image)#cv2.cvtColor(canny, cv2.COLOR_GRAY2BGR)

    print('Performing OCR...')
    result = reader.readtext(final)

    print('Detected text:')
    for (bbox, text, prob) in result:
        print(f'{text} - {prob:.2f}')
        if re.match(r'\b(0[1-9]|[12][0-9]|3[01])([/.\-])(0[1-9]|1[0-2])\2(\d{2}|\d{4})\b',text):
            drawBox(final, bbox, text, prob, (255,0,0))
        elif prob > 0.75:
            drawBox(final, bbox, text, prob, (0,255,0))
        elif prob > 0.5:
            drawBox(final, bbox, text, prob, (0,255,255))
        else:
            drawBox(final, bbox, text, prob, (0,0,255))

    print('Displaying image...')
    if showlayers:
        cv2.imshow('image',resize_image(image))
        cv2.waitKey()
        cv2.imshow('gray',resize_image(gray))
        cv2.waitKey()
        cv2.imshow('thresh',resize_image(thresh))
        cv2.waitKey()
    cv2.imshow('final',resize_image(final))
    cv2.waitKey()
    cv2.destroyAllWindows()

if '__main__' == __name__:
    reader = easyocr.Reader(['en','da'])
    #for i in range(18):
        #test_image(f'samples/sample_{i+1}.jpg',showlayers=False)
    test_image(f'samples/sample_13.jpg',showlayers=False)