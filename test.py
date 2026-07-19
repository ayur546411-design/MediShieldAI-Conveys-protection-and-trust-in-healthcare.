print("Program Started")

import torch
print("Torch Imported")

import cv2
print("OpenCV Imported")

import easyocr
print("EasyOCR Imported")

print(torch.__version__)
print(cv2.__version__)

reader = easyocr.Reader(['en'])

print("EasyOCR Loaded Successfully")