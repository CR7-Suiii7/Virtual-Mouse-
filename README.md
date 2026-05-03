# AI Virtual Mouse Project

An AI Virtual Mouse application that uses your webcam to track your hand gestures and allows you to control your computer's mouse pointer without any physical hardware.

## How it works

- **Move the Mouse:** Hold up your **Thumb, Index, and Middle fingers** while keeping your **Ring and Pinky fingers closed**. Move your hand around to guide the cursor.
- **Left Click / Double Click:** Close your **Thumb**. While keeping your middle finger open, close your **Index finger**. Do this gesture twice rapidly to trigger a Double Click!
- **Right Click:** Close your **Thumb**. While keeping your index finger open, close your **Middle finger**.
- **Scroll:** Make a **Fist** (all fingers closed). Moving your fist into the top third of the camera view will continuously scroll UP. Moving your fist into the bottom third of the camera view will continuously scroll DOWN. Hold your fist in the middle to stop scrolling.
- **Switch Tabs:** Open your **Full Palm** (all 5 fingers up). Swipe your hand physically to the **right** side of the camera view to switch to the right tab, and swipe to the **left** to switch to the left tab. To switch again, move your hand back to the center of the camera to "reset" the swipe!

## Dependencies
- `opencv-python`: For accessing the webcam and rendering visuals.
- `mediapipe`: Developed by Google, used here for robust hand tracking.
- `pyautogui`: For cross-platform mouse control. Used instead of `autopy` to ensure better compatibility with modern Windows systems.
- `numpy`: For fast coordinate math and interpolation.

## Setup Instructions

1. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the program:
   ```bash
   python virtual_mouse.py
   ```
3. A window will open showing your webcam feed. Press **'q'** while the window is focused to exit the application.
