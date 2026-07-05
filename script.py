import cv2
import numpy as np
import pyscreenshot as ps
import pytesseract
import asyncio


async def get_text():

    # box = (854, 560, 1687, 796) - Активирован + название
    pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
    # Только название (top, left, width, height)
    box = (964, 705, 1587, 788)
    # получение картинки по скрину
    im = np.array(ps.grab(bbox=box))
    img = np.array(im)
    # Перевод в серые оттенки
    img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    # Получение строки
    ans = pytesseract.image_to_string(img, lang='rus')

    if ans == '':
        return 'Текста не обнаружено.'
    else:
        data = dict([("answer", ans), ("image", img)])
        return data




