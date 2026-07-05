import cv2
import mediapipe as mp
import pyautogui
import math
import time
# Webcam size
cam_width, cam_height = 640, 480

# Screen size
screen_width, screen_height = pyautogui.size()

last_click_time=0
click_delay=0.4

# MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

# Webcam
cap = cv2.VideoCapture(0)
cap.set(3, cam_width)
cap.set(4, cam_height)

while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:

            # Draw hand landmarks
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            # Index finger tip (8)
            index_tip = hand_landmarks.landmark[8]
            thumb_tip = hand_landmarks.landmark[4]
            index_tip = hand_landmarks.landmark[8]

            x1 = int(index_tip.x * cam_width)
            y1 = int(index_tip.y * cam_height)

            x2 = int(thumb_tip.x * cam_width)
            y2 = int(thumb_tip.y * cam_height)

            distance = math.hypot(x2 - x1, y2 - y1)

            current_time = time.time()

            if distance < 30 and (current_time - last_click_time) > click_delay:
                pyautogui.click()
                last_click_time = current_time

                cv2.putText(frame, "CLICK", (50, 50),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1, (0, 0, 255), 2)
                        # Middle finger tip (12)
            middle_tip = hand_landmarks.landmark[12]

            x3 = int(middle_tip.x * cam_width)
            y3 = int(middle_tip.y * cam_height)

            # Distance between thumb and middle finger
            right_distance = math.hypot(x2 - x3, y2 - y3)

            # RIGHT CLICK
            if right_distance < 30 and (current_time - last_click_time) > click_delay:
                pyautogui.rightClick()
                last_click_time = current_time

                cv2.putText(frame, "RIGHT CLICK", (50, 100),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1, (255, 0, 0), 2)    

            # Thumb tip (4)
            thumb_tip = hand_landmarks.landmark[4]

            # Webcam coordinates
            x = int(index_tip.x * cam_width)
            y = int(index_tip.y * cam_height)

            # Draw a green circle
            cv2.circle(frame, (x, y), 10, (0, 255, 0), -1)

            # Move mouse
            screen_x = screen_width / cam_width * x
            screen_y = screen_height / cam_height * y
            pyautogui.moveTo(screen_x, screen_y)

            # Thumb coordinates
            tx = int(thumb_tip.x * cam_width)
            ty = int(thumb_tip.y * cam_height)

            # Distance between thumb and index finger
            distance = math.hypot(tx - x, ty - y)

            # Perform left click
            if distance < 30:
                pyautogui.click()
                cv2.putText(frame, "LEFT CLICK", (20, 50),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1, (0, 0, 255), 2)

    cv2.imshow("Virtual Mouse", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()