import pyautogui
import time
import os
import sys

# pega o caminho da pasta do .exe ou .py
if getattr(sys, 'frozen', False):
    base_path = sys._MEIPASS  # quando vira .exe
else:
    base_path = os.path.dirname(__file__)  # quando roda como .py

image_path = os.path.join(base_path, "googletranslate.png")

#Localizar a imagem
loc = pyautogui.locateCenterOnScreen(image_path, confidence=0.9)

pyautogui.click(loc)
pyautogui.press('right')
pyautogui.press('tab')
pyautogui.press('tab')
pyautogui.press('enter')