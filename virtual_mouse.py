import cv2
import numpy as np
import HandTrackingModule as htm
import time
import pyautogui

# Set pyautogui failsafe to False to prevent crashing if mouse hits screen corners
pyautogui.FAILSAFE = False

##########################
wCam, hCam = 640, 480
frameR = 100 # Frame Reduction
smoothening = 7
#########################

pTime = 0
plocX, plocY = 0, 0
clocX, clocY = 0, 0
lastClickTime = 0
leftClickState = 0
rightClickState = 0
tabSwipeState = 0

cap = cv2.VideoCapture(0)
cap.set(3, wCam)
cap.set(4, hCam)
cap.set(cv2.CAP_PROP_FPS, 60) # Force camera to 60 FPS for smoother tracking
detector = htm.handDetector(maxHands=1)
wScr, hScr = pyautogui.size()

# Optional: Pyautogui can be slightly slow by default, reduce the pause to make it responsive
pyautogui.PAUSE = 0

print("Virtual Mouse Started...")

# Setup window initially
cv2.namedWindow("AI Virtual Mouse", cv2.WINDOW_NORMAL)

while True:
    # 1. Find hand Landmarks
    success, img = cap.read()
    if not success:
        continue
        
    img = detector.findHands(img)
    lmList, bbox = detector.findPosition(img, draw=False)
    
    # 2. Get the tip of the index and middle fingers
    if len(lmList) != 0:
        x1, y1 = lmList[8][1:]
        x2, y2 = lmList[12][1:]
        
        # 3. Check which fingers are up
        fingers = detector.fingersUp()
        
        # 4. Thumb, Index, and Middle Fingers : Moving Mode
        if fingers[0] == 1 and fingers[1] == 1 and fingers[2] == 1 and fingers[3] == 0 and fingers[4] == 0:
            # 5. Convert Coordinates
            x3 = np.interp(x1, (frameR, wCam - frameR), (0, wScr))
            y3 = np.interp(y1, (frameR, hCam - frameR), (0, hScr))
            
            # 6. Smoothen Values
            clocX = plocX + (x3 - plocX) / smoothening
            clocY = plocY + (y3 - plocY) / smoothening
            
            # 7. Move Mouse
            try:
                # Invert x because camera is mirrored
                pyautogui.moveTo(wScr - clocX, clocY)
                cv2.circle(img, (x1, y1), 15, (255, 0, 255), cv2.FILLED)
                plocX, plocY = clocX, clocY
            except Exception as e:
                pass
            
        # Left Click: Thumb closed, Index closed, Middle open
        if fingers[0] == 0 and fingers[1] == 0 and fingers[2] == 1 and fingers[3] == 0 and fingers[4] == 0:
            if leftClickState == 0:
                timeSinceLastClick = time.time() - lastClickTime
                cv2.circle(img, (x2, y2), 15, (0, 255, 0), cv2.FILLED)
                if timeSinceLastClick < 0.6:
                    pyautogui.doubleClick()
                    lastClickTime = 0 # Reset to prevent triple click
                else:
                    pyautogui.click(button='left')
                    lastClickTime = time.time()
                leftClickState = 1
        else:
            leftClickState = 0
                
        # Right Click: Thumb closed, Index open, Middle closed
        if fingers[0] == 0 and fingers[1] == 1 and fingers[2] == 0 and fingers[3] == 0 and fingers[4] == 0:
            if rightClickState == 0:
                cv2.circle(img, (x1, y1), 15, (0, 0, 255), cv2.FILLED)
                pyautogui.click(button='right')
                rightClickState = 1
        else:
            rightClickState = 0
            
        # Scroll Mode: All fingers closed (Fist)
        if fingers[0] == 0 and fingers[1] == 0 and fingers[2] == 0 and fingers[3] == 0 and fingers[4] == 0:
            fist_y = lmList[9][2]
            # Neutral zone: 200 to 300
            if fist_y < 200:
                pyautogui.scroll(15)
                cv2.putText(img, "SCROLL UP", (50, 100), cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)
            elif fist_y > 300:
                pyautogui.scroll(-15)
                cv2.putText(img, "SCROLL DOWN", (50, 100), cv2.FONT_HERSHEY_PLAIN, 2, (0, 0, 255), 2)
                
        # Tab Switch Mode: Full palm open (All fingers up)
        if sum(fingers) == 5:
            palm_x = lmList[9][1]
            
            if 250 < palm_x < 390:
                tabSwipeState = 0 # Reset in the neutral zone
            
            if tabSwipeState == 0:
                if palm_x < 220:
                    pyautogui.hotkey('alt', 'tab')
                    tabSwipeState = 1
                elif palm_x > 420:
                    pyautogui.hotkey('alt', 'shift', 'tab')
                    tabSwipeState = 1
                    
            if palm_x < 220:
                cv2.putText(img, "APP RIGHT", (50, 100), cv2.FONT_HERSHEY_PLAIN, 2, (255, 255, 0), 2)
            elif palm_x > 420:
                cv2.putText(img, "APP LEFT", (50, 100), cv2.FONT_HERSHEY_PLAIN, 2, (255, 255, 0), 2)

    # 11. Frame Rate
    cTime = time.time()
    fps = 1 / (cTime - pTime) if (cTime - pTime) > 0 else 0
    pTime = cTime
    cv2.putText(img, f'FPS: {int(fps)}', (20, 50), cv2.FONT_HERSHEY_PLAIN, 3,
                (255, 0, 0), 3)
    
    # 12. Display
    # Continually enforce topmost property so it never gets hidden when opening/closing apps
    cv2.setWindowProperty("AI Virtual Mouse", cv2.WND_PROP_TOPMOST, 1)
    cv2.imshow("AI Virtual Mouse", img)
    
    # Exit on 'q' press
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
        
cap.release()
cv2.destroyAllWindows()
