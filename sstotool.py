import pyautogui
import pytesseract
import cv2
import numpy as np
from PIL import Image
import time
import pytesseract
pytesseract.pytesseract.tesseract_cmd = "/opt/homebrew/bin/tesseract"

# 🔹 If using Windows, set this path
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def take_screenshot():
    screenshot = pyautogui.screenshot()
    screenshot.save("screenshot.png")
    return screenshot


def find_text_and_click(target_text):
    print("Taking screenshot...")
    screenshot = take_screenshot()

    # Convert to OpenCV format
    img = np.array(screenshot)

    # Convert to grayscale
    img = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)

    # Apply threshold
    _, img = cv2.threshold(img, 150, 255, cv2.THRESH_BINARY)

    # NOW print OCR result
    print(pytesseract.image_to_string(img))

    # Get detailed OCR data
    data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)

    for i in range(len(data["text"])):
        word = data["text"][i]
        if target_text.lower() in word.lower():
            x = data["left"][i]
            y = data["top"][i]
            w = data["width"][i]
            h = data["height"][i]

            click_x = x + w // 2
            click_y = y + h // 2

            print(f"Found '{target_text}' at ({click_x}, {click_y})")
            pyautogui.click(click_x, click_y)
            return True

    print("Text not found.")
    return False


if __name__ == "__main__":
    time.sleep(3)  # Time to switch to target window
    find_text_and_click("Submit")
