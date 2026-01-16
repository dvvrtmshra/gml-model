class FingerCounter:
    def __init__(self):
        self.tipIds = [4, 8, 12, 16, 20]

    def countFingers(self, lmList):
        if len(lmList) == 0:
            return 0

        fingers = []

        # Thumb
        if lmList[self.tipIds[0]][1] > lmList[self.tipIds[0]-1][1]:
            fingers.append(1)
        else:
            fingers.append(0)

        # Other 4 fingers
        for i in range(1, 5):
            if lmList[self.tipIds[i]][2] < lmList[self.tipIds[i]-2][2]:
                fingers.append(1)
            else:
                fingers.append(0)

        return fingers.count(1)
