import cv2
from sys import argv
from numpy import array
from time import sleep
from datetime import datetime
from callibrate import pixels

DEBUG = not True
RED_THRESHOLD = 70

def log(texto):
    with open("log.txt", "a") as logfile:
        logfile.write(datetime.now().strftime("%Y-%m-%d-%H:%M:%S") + texto + "\n")
    return
def record(texto):
    with open("record.txt", "a") as logfile:
        logfile.write(datetime.now().strftime("%Y-%m-%d-%H:%M:%S ") + texto + "\n")
    return

cam = cv2.VideoCapture(0)




numbers = array([[ 1, 1, 1, 1, 1, 1, 0],  # 0
                 [ 0, 1, 1, 0, 0, 0, 0],  # 1
                 [ 1, 1, 0, 1, 1, 0, 1],  # 2
                 [ 1, 1, 1, 1, 0, 0, 1],  # 3
                 [ 0, 1, 1, 0, 0, 1, 1],  # 4
                 [ 1, 0, 1, 1, 0, 1, 1],  # 5
                 [ 1, 0, 1, 1, 1, 1, 1],  # 6
                 [ 1, 1, 1, 0, 0, 0, 0],  # 7
                 [ 1, 1, 1, 1, 1, 1, 1],  # 8
                 [ 1, 1, 1, 1, 0, 1, 1],  # 9
                 [ 0, 0, 0, 0, 0, 0, 0]])  # 0

for measure_index in range(10000):
    ret, frame = cam.read()

    if ret:

        # cada hora guardamos una foto, por si acaso
        if measure_index % 60 == 0:
            cv2.imwrite(f"photo{measure_index}.jpg", frame)

        interpreted_value = 0
        for number in range(5):
            interpreted_digit = 0
            observed_segments = array([False] * 7)
            for segment in range(7):
                observed_segments[segment] = frame[pixels[number * 7 + segment][1]][pixels[number * 7 + segment][0]][2] > RED_THRESHOLD
            for i in range(len(numbers)):
                if (observed_segments == numbers[i]).all():
                    interpreted_digit = i
                    break
            else:
                log(f"failed to interpret number {number}, segments: {observed_segments}")
            if DEBUG:
                print(f"number {number} : {interpreted_digit}")
            interpreted_value += interpreted_digit * 10 ** (number - 2) # Los numeros se deben contar de derecha a izquierda

        record(f"{measure_index}: {interpreted_value}")
    else:
        log(f"Failed to capture image: {measure_index}")

    if not DEBUG:
        sleep(60)

# 4. Release the camera resource
cam.release()
cv2.destroyAllWindows()
