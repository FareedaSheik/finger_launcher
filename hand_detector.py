import cv2
import mediapipe as mp

class HandDetector:
    def __init__(self, maxHands=1):
        self.hands = mp.solutions.hands.Hands(max_num_hands=maxHands)
        self.mpDraw = mp.solutions.drawing_utils
        self.tipIds = [4, 8, 12, 16, 20]

    def findHands(self, img):
        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(imgRGB)
        if self.results.multi_hand_landmarks:
            for handLms in self.results.multi_hand_landmarks:
                self.mpDraw.draw_landmarks(img, handLms, mp.solutions.hands.HAND_CONNECTIONS)
        return img

    def countFingers(self, img):
        fingerCount = 0
        h, w, _ = img.shape
        lmList = []

        if self.results.multi_hand_landmarks:
            for handLms in self.results.multi_hand_landmarks:
                for id, lm in enumerate(handLms.landmark):
                    lmList.append((int(lm.x * w), int(lm.y * h)))

            fingers = []

            # Thumb
            fingers.append(1 if lmList[self.tipIds[0]][0] > lmList[self.tipIds[0] - 1][0] else 0)

            # Fingers
            for id in range(1, 5):
                fingers.append(1 if lmList[self.tipIds[id]][1] < lmList[self.tipIds[id] - 2][1] else 0)

            fingerCount = fingers.count(1)

        return fingerCount
