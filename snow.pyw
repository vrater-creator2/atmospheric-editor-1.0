import tkinter as tk
import random

# Настройки окна поверх всех окон и прозрачности
root = tk.Tk()
root.attributes("-fullscreen", True)
root.attributes("-topmost", True)
root.attributes("-transparentcolor", "black")
root.overrideredirect(True)

# Делаем окно "прокликиваемым" (чтобы не мешало нажимать на ярлыки)
import ctypes
hwnd = ctypes.windll.user32.GetParent(root.winfo_id())
style = ctypes.windll.user32.GetWindowLongW(hwnd, -20)
ctypes.windll.user32.SetWindowLongW(hwnd, -20, style | 0x80000 | 0x20)

width = root.winfo_screenwidth()
height = root.winfo_screenheight()

canvas = tk.Canvas(root, width=width, height=height, bg="black", highlightthickness=0)
canvas.pack()

# Создаем 100 снежинок
flakes = []
for _ in range(100):
    x = random.randint(0, width)
    y = random.randint(0, height)
    size = random.randint(2, 5)
    speed = random.uniform(1.0, 3.5)
    flake = canvas.create_oval(x, y, x + size, y + size, fill="white", outline="")
    flakes.append([flake, speed, random.uniform(-0.5, 0.5)])

def animate():
    for item in flakes:
        flake, speed, drift = item
        canvas.move(flake, drift, speed)
        coords = canvas.coords(flake)
        if coords[1] > height:
            new_x = random.randint(0, width)
            size = coords[2] - coords[0]
            canvas.coords(flake, new_x, -10, new_x + size, -10 + size)
    root.after(20, animate)

animate()
root.mainloop()
