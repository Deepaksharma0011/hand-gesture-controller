import cv2
import mediapipe as mp
from controller import Controller

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Camera index 0 nahi mili, index 1 try kar raha hoon...")
    cap = cv2.VideoCapture(1)

mpHands = mp.solutions.hands
hands = mpHands.Hands()
mpDraw = mp.solutions.drawing_utils

while True:
    success, img = cap.read()

    if not success or img is None:
        print("Camera frame nahi mila!")
        continue

    img = cv2.flip(img, 1)
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGB)

    if results.multi_hand_landmarks:
        Controller.hand_Landmarks = results.multi_hand_landmarks[0]
        mpDraw.draw_landmarks(img, Controller.hand_Landmarks, mpHands.HAND_CONNECTIONS)
        
        Controller.update_fingers_status()

        # === Purane Features ===
        Controller.cursor_moving()
        Controller.detect_scrolling()
        Controller.detect_zoomming()
        Controller.detect_clicking()
        Controller.detect_dragging()

        # === Nae Features ===
        Controller.detect_volume()        # Volume Up / Down
        Controller.detect_mute()          # Mute / Unmute
        Controller.detect_alt_tab()       # Alt+Tab
        Controller.detect_screenshot()    # Screenshot
        Controller.detect_copy_paste_undo()   # Copy / Paste / Undo
        Controller.detect_window_controls()   # New Tab / Close Tab / Refresh / Play-Pause / Desktop

    # Screen pe gesture guide dikhao
    cv2.putText(img, "ESC = Quit", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    cv2.imshow('Hand Tracker', img)
    if cv2.waitKey(5) & 0xff == 27:
        break

cap.release()
cv2.destroyAllWindows()