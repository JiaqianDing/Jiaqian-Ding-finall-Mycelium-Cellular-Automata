import cv2
import mediapipe as mp
import time

def detect_gesture(hand):
    index = hand[8].y < hand[6].y
    middle = hand[12].y < hand[10].y
    ring = hand[16].y < hand[14].y
    pinky = hand[20].y < hand[18].y

    if index and middle and ring and pinky:
        return "expand"

    elif not index and not middle and not ring and not pinky:
        return "contract"

    elif index and not middle and not ring and not pinky:
        return "local"

    else:
        return "idle"

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
RunningMode = mp.tasks.vision.RunningMode

options = HandLandmarkerOptions(
    base_options=BaseOptions(
       model_asset_path="hand_landmarker.task"
    ),
    running_mode=RunningMode.VIDEO,
    num_hands=1
)

landmarker = HandLandmarker.create_from_options(options)

cap = cv2.VideoCapture(0)

while True:
    ret,frame = cap.read()

    if not ret:
        break
    frame = cv2.flip(frame,1)

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=rgb_frame

    )

    timestamp = time.monotonic_ns() // 1000000

    result = landmarker.detect_for_video(
        mp_image,timestamp
    )

    gesture = "idle"
    for hand in result.hand_landmarks:
        gesture = detect_gesture(hand)
        for landmark in hand:
            h,w,_ = frame.shape

            x = int(landmark.x *w)
            y = int(landmark.y *h)

            cv2.circle(frame,(x,y),5,(0,255,0),-1)

    cv2.putText(frame, gesture, (20,50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1, (0,255,0), 2)

    cv2.imshow("Hand Tracking",frame)

    if cv2.waitKey(1) == ord("q"):
        break

cap.release()
landmarker.close()
cv2.destroyAllWindows()


