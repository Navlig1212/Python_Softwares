import os
from pyautogui import click, press, locateCenterOnScreen

caminho_imagem = os.path.join(os.path.dirname(__file__), "googletranslate.png")
loc_google = locateCenterOnScreen(caminho_imagem, confidence=0.8)
click(loc_google)
press('right')
press('tab')
press('tab')
press('enter')


