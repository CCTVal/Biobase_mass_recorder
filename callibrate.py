import cv2
from numpy import array

pixels = array([[393, 223], [409, 251], [393, 299], [366, 315], [351, 286], [366, 240], [380, 268],
                [313, 202], [320, 240], [320, 240], [320, 240], [320, 240], [320, 240], [320, 240],
                [320, 260], [320, 240], [320, 240], [320, 240], [320, 240], [320, 240], [320, 240],
                [320, 240], [320, 240], [320, 240], [320, 240], [320, 240], [320, 240], [320, 240],
                [320, 240], [320, 240], [320, 240], [320, 240], [320, 240], [320, 240], [320, 240]])

dot = array([335, 240])
# We overwrite pixels array. Only focus on first eight values
for number in range(5):
    for segment in range(7):
        pixels[number * 7 + segment] = pixels[segment] + (pixels[7] - pixels[0]) * number

pixels = pixels

if __name__ == "__main__":
    frame = cv2.imread("photo0.jpg")
    output_image = frame.copy()
    for x, y in pixels:
        w, h = 1, 1
        cv2.rectangle(output_image, (x - w, y - h), (x + w, y + h), (0, 0, 255), 2)
    print("Generating image with pixels positions:")
    cv2.imwrite("check_pixels_positions.jpg", output_image)