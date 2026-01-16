import cv2
from hand_tracking.hand_detector import HandDetector
from hand_tracking.finger_counter import FingerCounter
from hand_tracking.gesture_mapper import GestureMapper
from control.earth_controller import EarthController

cap = cv2.VideoCapture(0)

detector = HandDetector()
counter = FingerCounter()
mapper = GestureMapper()
controller = EarthController()

while True:
    success, img = cap.read()
    img = detector.findHands(img)
    lmList = detector.findPosition(img)

    if lmList:
        fingers = counter.countFingers(lmList)
        gesture = mapper.mapGesture(fingers)

        cv2.putText(img, gesture, (30,80),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0,255,0), 3)

        if gesture == "ZOOM_IN":
            controller.zoomIn()
        elif gesture == "ZOOM_OUT":
            controller.zoomOut()
        elif gesture == "MOVE":
            controller.move()
        elif gesture == "ROTATE":
            controller.rotate()

    cv2.imshow("Gesture Earth Control", img)
    if cv2.waitKey(1) & 0xFF == 27:
        break
