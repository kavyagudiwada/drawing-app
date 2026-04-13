import tkinter as tk
from tkinter import colorchooser, filedialog
from PIL import ImageGrab

# ---------------- WINDOW ----------------
root = tk.Tk()
root.title("Mini Paint Pro 🎨")
root.geometry("1000x700")

# ---------------- VARIABLES ----------------
current_color = "black"
brush_size = 5
tool = "brush"

start_x, start_y = None, None
actions = []

polygon_points = []

# ---------------- CANVAS ----------------
canvas = tk.Canvas(root, bg="white", width=1000, height=550)
canvas.pack()

# ---------------- DRAW START ----------------
def start_draw(event):
    global start_x, start_y, polygon_points

    start_x, start_y = event.x, event.y

    # Polygon point collecting
    if tool == "polygon":
        polygon_points.append((event.x, event.y))


# ---------------- DRAW MOVE (Brush / Eraser) ----------------
def draw(event):
    global start_x, start_y

    if tool == "brush":
        item = canvas.create_line(
            start_x, start_y, event.x, event.y,
            fill=current_color,
            width=brush_size,
            capstyle=tk.ROUND,
            smooth=True
        )
        actions.append(item)
        start_x, start_y = event.x, event.y

    elif tool == "eraser":
        item = canvas.create_line(
            start_x, start_y, event.x, event.y,
            fill="white",
            width=brush_size,
            capstyle=tk.ROUND,
            smooth=True
        )
        actions.append(item)
        start_x, start_y = event.x, event.y


# ---------------- DRAW END (Shapes) ----------------
def end_draw(event):
    global polygon_points

    if tool == "rectangle":
        item = canvas.create_rectangle(
            start_x, start_y, event.x, event.y,
            outline=current_color,
            width=brush_size
        )
        actions.append(item)

    elif tool == "circle":
        item = canvas.create_oval(
            start_x, start_y, event.x, event.y,
            outline=current_color,
            width=brush_size
        )
        actions.append(item)

    elif tool == "line":
        item = canvas.create_line(
            start_x, start_y, event.x, event.y,
            fill=current_color,
            width=brush_size
        )
        actions.append(item)

    elif tool == "triangle":
        item = canvas.create_polygon(
            start_x, start_y,
            event.x, event.y,
            (start_x + event.x) // 2, start_y - 80,
            outline=current_color,
            fill="",
            width=brush_size
        )
        actions.append(item)

    elif tool == "polygon":
        if len(polygon_points) >= 3:
            item = canvas.create_polygon(
                polygon_points,
                outline=current_color,
                fill="",
                width=brush_size
            )
            actions.append(item)
            polygon_points = []


# ---------------- TOOL FUNCTIONS ----------------
def set_tool(t):
    global tool, polygon_points
    tool = t
    polygon_points = []

def choose_color():
    global current_color
    color = colorchooser.askcolor()[1]
    if color:
        current_color = color

def change_size(val):
    global brush_size
    brush_size = int(val)

def clear_canvas():
    canvas.delete("all")
    actions.clear()

def undo():
    if actions:
        canvas.delete(actions.pop())


# ---------------- SAVE IMAGE ----------------
def save_image():
    file = filedialog.asksaveasfilename(defaultextension=".png")
    if file:
        x = root.winfo_rootx() + canvas.winfo_x()
        y = root.winfo_rooty() + canvas.winfo_y()
        x1 = x + canvas.winfo_width()
        y1 = y + canvas.winfo_height()

        ImageGrab.grab().crop((x, y, x1, y1)).save(file)


# ---------------- BINDINGS ----------------
canvas.bind("<Button-1>", start_draw)
canvas.bind("<B1-Motion>", draw)
canvas.bind("<ButtonRelease-1>", end_draw)


# ---------------- UI ----------------
frame = tk.Frame(root)
frame.pack(pady=10)

tk.Button(frame, text="Brush 🖌", command=lambda: set_tool("brush")).grid(row=0, column=0)
tk.Button(frame, text="Eraser 🧽", command=lambda: set_tool("eraser")).grid(row=0, column=1)

tk.Button(frame, text="Line ➖", command=lambda: set_tool("line")).grid(row=0, column=2)
tk.Button(frame, text="Rect ▭", command=lambda: set_tool("rectangle")).grid(row=0, column=3)
tk.Button(frame, text="Circle ⚪", command=lambda: set_tool("circle")).grid(row=0, column=4)
tk.Button(frame, text="Triangle 🔺", command=lambda: set_tool("triangle")).grid(row=0, column=5)
tk.Button(frame, text="Polygon 🔷", command=lambda: set_tool("polygon")).grid(row=0, column=6)

tk.Button(frame, text="Color 🎨", command=choose_color).grid(row=0, column=7)
tk.Button(frame, text="Undo ↩", command=undo).grid(row=0, column=8)
tk.Button(frame, text="Clear 🧹", command=clear_canvas).grid(row=0, column=9)
tk.Button(frame, text="Save 💾", command=save_image).grid(row=0, column=10)

# Brush size slider
slider = tk.Scale(root, from_=1, to=20, orient=tk.HORIZONTAL,
                  label="Brush Size", command=change_size)
slider.set(5)
slider.pack()

# ---------------- RUN ----------------
root.mainloop()