import keyboard as key
import time
from PIL import ImageGrab

# runs on the hotkeys 
def output():
  # takes an screenshot 
  # add an name change counter

  screenshot = ImageGrab.grab()
  screenshot.save("screenshot_1.png")
  print("took the screenshot")

# hotkey
while True:
  if key.is_pressed('win+shift+o'):
    output()
    time.sleep(1)
    

# i need to remove the while loop(Polling) and add an even basedd function-reacts

# Add the change to the ID of the screenshot 
