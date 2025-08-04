import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("GUI Timer")
root.geometry("300x200")
root.resizable(False, False)

a = None
timer_id = None

def countdown_logic():
    global a, timer_id
    
    if a > 0:
        timer_label.config(text=f"Time remaining: {a}")
        a -= 1
        timer_id = root.after(1000, countdown_logic)
    elif a == 0:
        timer_label.config(text="Time's up!")
        messagebox.showinfo("Timer", "Time's up!")
        timer_id = None

def timer():
    global a, timer_id
    
    try:
        a = int(entry.get())
        if a <= 0:
            messagebox.showerror("Error", "Can only accept a positive number.")
            return

    except ValueError:
        messagebox.showerror("Error", "Can only accept a positive number.")
        return

    if timer_id:
        root.after_cancel(timer_id)
        
    countdown_logic()

def stop():
    global timer_id
    if timer_id:
        root.after_cancel(timer_id)
        timer_id = None
        timer_label.config(text="Timer stopped.")

main_frame = tk.Frame(root, padx=20, pady=20)
main_frame.pack(expand=True)

instructions_label = tk.Label(main_frame, text="Type the desired countdown in seconds:")
instructions_label.pack(pady=(0, 5))

entry = tk.Entry(main_frame, width=10)
entry.pack(pady=5)
entry.insert(0, "10")

button_frame = tk.Frame(main_frame)
button_frame.pack(pady=10)

start_button = tk.Button(button_frame, text="Start", command=timer)
start_button.pack(side=tk.LEFT, padx=5)

stop_button = tk.Button(button_frame, text="Stop", command=stop)
stop_button.pack(side=tk.RIGHT, padx=5)

timer_label = tk.Label(main_frame, text="", font=("Helvetica", 16))
timer_label.pack(pady=10)

if __name__ == "__main__":
    root.mainloop()