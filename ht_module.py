import cv2
import mediapipe as mp
import time


class handDetector():
    def __init__(self,
                 mode=False,
                 max_num_hands=2,
                 min_detection_confidence=0.5,
                 min_tracking_confidence=0.5):

        self.mode = mode
        self.max_num_hands = max_num_hands
        self.min_detection_confidence = min_detection_confidence
        self.min_tracking_confidence = min_tracking_confidence

        self.mp_hands = mp.solutions.hands

        self.hands = self.mp_hands.Hands(
            static_image_mode=self.mode,
            max_num_hands=self.max_num_hands,
            min_detection_confidence=self.min_detection_confidence,
            min_tracking_confidence=self.min_tracking_confidence
        )

        self.mp_draw = mp.solutions.drawing_utils
        self.tipIds = [4, 8, 12, 16, 20]

        self.results = None

    def findHands(self, frame, draw=True):
        imgRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(imgRGB)

        if self.results.multi_hand_landmarks:
            for handLms in self.results.multi_hand_landmarks:
                if draw:
                    self.mp_draw.draw_landmarks(
                        frame,
                        handLms,
                        self.mp_hands.HAND_CONNECTIONS
                    )

        return frame

    def findPosition(self, frame, handNo=0, draw=True):

        self.lmList = []

        if self.results and self.results.multi_hand_landmarks:

            myHand = self.results.multi_hand_landmarks[handNo]

            h, w, c = frame.shape

            for id, lm in enumerate(myHand.landmark):

                cx, cy = int(lm.x * w), int(lm.y * h)

                self.lmList.append([id, cx, cy])

                if draw:
                    cv2.circle(frame, (cx, cy), 5, (255, 0, 255), cv2.FILLED)
                    cv2.putText(frame, str(id), (cx + 5, cy + 5),
                                cv2.FONT_HERSHEY_PLAIN, 1,
                                (0, 255, 0), 1)

        return self.lmList
    

    def fingersUp(self):
        fingers = []

        # Thumb
        if self.lmList[self.tipIds[0]][1] < self.lmList[self.tipIds[0] - 1][1]:
            fingers.append(1)
        else:
            fingers.append(0)

        # Other four fingers
        for id in range(1, 5):
            if self.lmList[self.tipIds[id]][2] < self.lmList[self.tipIds[id] - 2][2]:
                fingers.append(1)
            else:
                fingers.append(0)

        return fingers


def main():

    pTime = 0
    cap = cv2.VideoCapture(0)

    detector = handDetector()

    while True:

        success, frame = cap.read()

        if not success:
            break

        frame = detector.findHands(frame)
        lmList = detector.findPosition(frame)

        if len(lmList) != 0:
            # Print thumb tip coordinates (Landmark ID 4)
            print(lmList[4])

        cTime = time.time()
        fps = 1 / (cTime - pTime)
        pTime = cTime

        cv2.putText(frame,
                    f'FPS: {int(fps)}',
                    (20, 40),
                    cv2.FONT_HERSHEY_COMPLEX,
                    1,
                    (255, 66, 75),
                    2)

        cv2.imshow("Hand Tracking", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()