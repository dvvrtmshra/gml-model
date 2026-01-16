class GestureMapper:
    def mapGesture(self, fingerCount):
        if fingerCount == 1:
            return "MOVE"
        elif fingerCount == 2:
            return "ZOOM_IN"
        elif fingerCount == 3:
            return "ZOOM_OUT"
        elif fingerCount == 4:
            return "ROTATE"
        elif fingerCount == 5:
            return "STOP"
        else:
            return "NONE"
