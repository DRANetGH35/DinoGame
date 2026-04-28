from PIL import ImageGrab, ImageDraw, Image
import time
import pyautogui
import mss
import mss.tools

dino = [80, 670, 200, 820]
coords = [700, 750, 750, 800]
target = (725, 775)

time.sleep(1)
pyautogui.press('f5')
time.sleep(1)
pyautogui.press('space')
time.sleep(2 )
i = 0
screenshot = ImageGrab.grab()
draw = ImageDraw.Draw(screenshot)
draw.rectangle(coords, outline='red')
screenshot.save('screenshot.png')
while True:
    i += 1
    with mss.MSS() as sct:
        #screenshot = ImageGrab.grab()
        #draw = ImageDraw.Draw(screenshot)
        #draw.rectangle([700, 750, 705, 755], outline='red')
        #screenshot.save(f"big_ss_{i}.png")
        monitor = {"top": 700, "left": 500                                      , "width": 5, "height": 5   }
        output = ("mss_screenshot.png")
        sct_img = sct.grab(monitor)
        img = Image.frombytes("RGB", sct_img.size, sct_img.bgra, "raw", "BGRX")
        downscaled_img = img.resize((1, 1))
        avg_color = downscaled_img.getpixel((0, 0))
        #img.save(f"screenshot{i}.png")
        if avg_color[0] < 255:
            pyautogui.press('space')
    #draw.rectangle(coords, outline='red')
    #screenshot.save(f'screenshot{i}.png')


print(screenshot.getpixel((1,1)))
