import cv2
from sys import argv
import tkinter as tk
from PIL import Image, ImageTk
from numpy import array

# constants
RED_THRESHOLD = 80
WIDTH = 1600
HEIGHT = 1200
workwidth = 800
workheight = 600


pixels = array([[0, 0]] * (7 * 4 + 1)) # 4 seven-segment numbers + dot
dot_index = 7 * 4
pixel_index = dot_index # dot coordinates will be last, but will be assigned first
segments = [[False] * 7] * 4


def on_click(event=None):
    global pixels, dot_index, pixel_index, image, segments, photo
    image_x, image_y = event.x * WIDTH / workwidth, event.y * HEIGHT / workheight
    pixels[pixel_index] = (image_x, image_y)
    print(pixels[pixel_index])
    pixel_index = (pixel_index + 1)
    if pixel_index > dot_index:
        pixel_index = 0
    elif pixel_index == 8:
        pixel_index = dot_index
        for number in range(4):
            for segment in range(7):
                pixels[number * 7 + segment] = pixels[segment] + (pixels[7] - pixels[0]) * number
                [x,y] = pixels[number * 7 + segment]
                segments[number][segment] = image[y,x][2] > RED_THRESHOLD
                print("imagey,x:", image[y,x][2])

        for a in segments:
            print(a)
        print(pixels)
        # Draw bounding box and circle properties on the output image for visualization
        w = 1
        h = 1
        output_image = image.copy()
        for x, y in pixels:
            cv2.rectangle(output_image, (x - w, y - h), (x + w, y + h), (100, 0, 0), 2)
            #cv2.putText(output_image, f"x: {x}, y: {y}", (x - w, y - h - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (100, 0, 0), 2)
        # Display the image with pixels
        print("Generating images with detected circles:")
        cv2.imwrite(image_path + "_new.jpg", output_image)
    

# Load the image
try:
    image_path = argv[1]
except IndexError:
    image_path = "foto_balanza_01.jpeg"
    print("No image filename received. Will use default value, " + image_path)
image = cv2.imread(image_path)

if image is None:
    print(f"Error: Could not load image from {image_path}")
else:

    # init    
    root = tk.Tk()

    # load image
    imagen = Image.open(image_path)
    imagen = imagen.resize((workwidth, workheight), Image.BICUBIC)
    photo = ImageTk.PhotoImage(imagen)
    
    # label with image
    l = tk.Label(root, image=photo, borderwidth=0, highlightthickness=0)
    l.pack()

    # bind click event to image
    l.bind('<Button-1>', on_click)

    # button with image binded to the same function 
    b = tk.Button(root, image=photo, command=on_click)
    #b.pack()
    '''
    # button with text closing window
    b = tk.Button(root, text="Close", command=root.destroy)
    b.pack()
   '''     
    # "start the engine"
    root.mainloop()
    '''
    # Draw bounding box and circle properties on the output image for visualization
    w = 1
    h = 1
    cv2.rectangle(output_image, (x - w, y - h), (x + w, y + h), (100, 0, 0), 2)
    cv2.putText(output_image, f"x: {x}, y: {y}", (x - w, y - h - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (100, 0, 0), 2)

    # Display the image with detected circles for verification
    print("Generating images with detected circles:")
    cv2.imwrite(image_path + "_new.jpg", output_image)
    '''
