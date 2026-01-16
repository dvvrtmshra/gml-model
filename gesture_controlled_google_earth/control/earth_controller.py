import pyautogui

class EarthController:

    def zoomIn(self):
        pyautogui.scroll(300)

    def zoomOut(self):
        pyautogui.scroll(-300)

    def move(self):
        pyautogui.dragRel(40, 0, duration=0.1)

    def rotate(self):
        pyautogui.dragRel(0, 40, duration=0.1)

    def stop(self):
        pass
