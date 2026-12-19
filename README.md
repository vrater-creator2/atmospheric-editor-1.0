# ❄️ snow.pyw (v1.0)

A minimalist, ultra-lightweight falling snow overlay for Windows desktops. Built purely with Python's built-in standard library (`tkinter` & `ctypes`), it runs silently in the background without a console window or third-party dependencies.

---

## ✨ Features

* **👻 Click-Through Overlay:** Snowflakes fall gently across your entire screen without blocking mouse clicks on desktop icons, taskbar, or open windows.
* **🪶 Zero Dependencies:** Uses only Python's standard library — no `pip install` required.
* **🔇 Silent Background Execution (`.pyw`):** Runs cleanly via `pythonw.exe` with no terminal window popping up.
* **🚀 Easy Windows Startup:** Drop it into your startup folder to automatically launch whenever you turn on your PC.

---

## 🚀 How to Run

1. Make sure **Python 3.x** is installed on Windows.
2. Double-click `snow.pyw` to start the snowfall.

### ⚙️ Run Automatically at Startup
1. Press `Win + R` on your keyboard.
2. Type `shell:startup` and press **Enter**.
3. Place `snow.pyw` (or its shortcut) inside the opened folder.

### 🛑 How to Stop
Since `.pyw` runs without a visible window:
1. Press `Ctrl + Shift + Esc` to open **Task Manager**.
2. Find `Python` (`pythonw.exe`) in the list and click **End task**.
