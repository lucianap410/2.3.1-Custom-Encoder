import tkinter as tk
import turtle as trtl
from PIL import ImageGrab, Image
import colorsys  # Used to create the rainbow colors

BLOCK_SIZE = 21 
TRTL_START_LOC = 220
message = "Colorful!"

# Convert message to bits (same as your logic)
bits_as_ints = []
for cha in message:
    binary_str = '{0:08b}'.format(ord(cha))
    for bit in binary_str:
        bits_as_ints.append(bit)

screen = trtl.getscreen()
screen.setup(1.0, 1.0)
trtl.colormode(255) # Allow RGB colors up to 255

painter = trtl.Turtle()
painter.penup()
painter.speed(0)
painter.goto(-TRTL_START_LOC, TRTL_START_LOC)

# 1. Red Marker (Still needed for the decoder to find the start)
painter.shape("square")
painter.color(255, 0, 0)
painter.stamp()

# 2. Draw bits with different shapes and colors
for index, bit in enumerate(bits_as_ints):
    painter.forward(BLOCK_SIZE)
    
    if index % 8 == 0:
        painter.goto(-TRTL_START_LOC, painter.ycor() - BLOCK_SIZE)
    
    # Calculate a dynamic rainbow color based on the index
    # hue cycles from 0.0 to 1.0
    hue = (index / len(bits_as_ints)) 
    rgb = colorsys.hsv_to_rgb(hue, 1.0, 0.8) # Convert to RGB
    color = (int(rgb[0]*255), int(rgb[1]*255), int(rgb[2]*255))
    painter.color(color)

    if bit == '1':
        painter.shape("circle") # 1s are Circles
        painter.stamp()
    else:
        painter.shape("square") # 0s are small Squares
        painter.shapesize(0.5)  # Make 0s smaller to look different
        painter.stamp()
        painter.shapesize(1.0)  # Reset size

# Saving logic (same as your original)
def create_image():
    root = trtl.getcanvas().winfo_toplevel()
    x0, y0 = root.winfo_rootx(), root.winfo_rooty()
    x1, y1 = x0 + root.winfo_width(), y0 + root.winfo_height()
    painter.hideturtle()
    ImageGrab.grab().crop((x0, y0, x1, y1)).save("output.png")

try:
    create_image()
    tk.messagebox.showinfo(message="Captured in output.png")
except:
    trtl.mainloop()