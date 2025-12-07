import cv2
import pyautogui
import datetime
import os

# Create folders for saving
if not os.path.exists("photos"):
    os.makedirs("photos")
if not os.path.exists("screenshots"):
    os.makedirs("screenshots")

# Open camera
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ Could not open camera.")
    exit()

print("✅ Camera started!")
print("Press 's' to save photo, 'p' to take screenshot, 'q' to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        print("❌ Failed to grab frame.")
        break

    # Show live video
    cv2.imshow("Camera Feed", frame)

    # Wait for key press
    key = cv2.waitKey(1) & 0xFF

    if key == ord('s'):
        filename = f"photos/photo_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
        cv2.imwrite(filename, frame)
        print(f"📸 Saved photo: {filename}")

    elif key == ord('p'):
        filename = f"screenshots/screenshot_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        screenshot = pyautogui.screenshot()
        screenshot.save(filename)
        print(f"🖼️ Saved screenshot: {filename}")

    elif key == ord('q'):
        print("👋 Exiting...")
        break

cap.release()
cv2.destroyAllWindows()
