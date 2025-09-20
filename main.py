import tkinter as tk
from tkinter import messagebox
import time
import threading

# Countdown function
def start_timer():
    try:
        total_time = int(entry.get())
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter time in seconds")
        return
    
    def run():
        nonlocal total_time
        while total_time > 0:
            mins, secs = divmod(total_time, 60)
            timer_display = f"{mins:02d}:{secs:02d}"
            label.config(text=timer_display)
            time.sleep(1)
            total_time -= 1
        label.config(text="00:00")
        messagebox.showinfo("Time’s Up!", "Countdown Finished!")

    threading.Thread(target=run).start()

# Tkinter GUI
root = tk.Tk()
root.title("Countdown Timer")
root.geometry("300x200")

# Input field
tk.Label(root, text="Enter time (in seconds):").pack(pady=5)
entry = tk.Entry(root, justify="center")
entry.pack(pady=5)

# Start button
start_btn = tk.Button(root, text="Start Timer", command=start_timer)
start_btn.pack(pady=10)

# Timer display
label = tk.Label(root, text="00:00", font=("Helvetica", 30))
label.pack(pady=20)

root.mainloop()

