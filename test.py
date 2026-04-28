from PIL import ImageGrab, ImageDraw
import time
import pyautogui
from pynput import keyboard, mouse



def on_click(x, y, button, pressed):
    print(x, y)

def on_press(key):
    print('key pressed')
    if key == keyboard.Key.f12:
        print('f12')
        screenshot = ImageGrab.grab()
        draw = ImageDraw.Draw(screenshot)
        rect = [mouse.position[0] - 5, mouse.position[1] - 5, mouse.position[0] + 5, mouse.position[1] + 5]
        draw.rectangle(rect, outline='red')
        screenshot.save('screenshot.png')
        print(screenshot.getpixel(mouse.position))

'''
with keyboard.Listener(
        on_press=on_press
        ) as listener:
    listener.join()
'''

with mouse.Listener(
    on_click=on_click
) as listener:
    listener.join()