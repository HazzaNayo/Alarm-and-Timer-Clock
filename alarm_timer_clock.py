# Import Required Library
from tkinter import *
from tkinter import messagebox
import datetime
import time
import winsound
from threading import Thread
import os

# Create Object
root = Tk()
root.title("Alarm Clock & Timer")
root.geometry("400x450")
root.configure(bg="#1a1a2e")
root.resizable(False, False)

# Global variables
alarm_running = False
timer_running = False
alarm_thread = None
timer_thread = None
timer_seconds = 0

# ===== ALARM FUNCTIONS =====
def start_alarm():
    global alarm_running, alarm_thread
    
    if alarm_running:
        messagebox.showwarning("Warning", "Alarm sudah aktif!")
        return
    
    alarm_running = True
    status_label.config(text="⏰ ALARM AKTIF", fg="#00ff00")
    set_button.config(state=DISABLED, bg="#555555")
    stop_button.config(state=NORMAL, bg="#ff4444")
    
    # Disable editing while alarm is running
    hour_spinbox.config(state=DISABLED)
    minute_spinbox.config(state=DISABLED)
    second_spinbox.config(state=DISABLED)
    
    alarm_thread = Thread(target=alarm_loop, daemon=True)
    alarm_thread.start()

def stop_alarm_func():
    global alarm_running
    alarm_running = False
    status_label.config(text="⏹ ALARM DIMATIKAN", fg="#ffaa00")
    set_button.config(state=NORMAL, bg="#4CAF50")
    stop_button.config(state=DISABLED, bg="#555555")
    
    # Enable editing when alarm is stopped
    hour_spinbox.config(state=NORMAL)
    minute_spinbox.config(state=NORMAL)
    second_spinbox.config(state=NORMAL)

def alarm_loop():
    global alarm_running
    
    while alarm_running:
        set_alarm_time = f"{int(hour_spinbox.get()):02d}:{int(minute_spinbox.get()):02d}:{int(second_spinbox.get()):02d}"
        time.sleep(1)
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        
        if current_time == set_alarm_time and alarm_running:
            messagebox.showinfo("⏰ ALARM!", f"Waktu sudah tiba!\n{set_alarm_time}")
            
            # Play sound multiple times
            for i in range(5):
                if os.path.exists("sound.wav"):
                    winsound.PlaySound("sound.wav", winsound.SND_ASYNC)
                else:
                    # Beep dengan frekuensi dan durasi berbeda
                    winsound.Beep(1000, 500)  # 1000 Hz, 500ms
                    time.sleep(0.3)
                    winsound.Beep(1200, 500)  # 1200 Hz, 500ms
            
            alarm_running = False
            status_label.config(text="✓ ALARM SELESAI", fg="#00ffff")
            set_button.config(state=NORMAL, bg="#4CAF50")
            stop_button.config(state=DISABLED, bg="#555555")
            hour_spinbox.config(state=NORMAL)
            minute_spinbox.config(state=NORMAL)
            second_spinbox.config(state=NORMAL)
            break

# ===== TIMER FUNCTIONS =====
def start_timer():
    global timer_running, timer_thread, timer_seconds
    
    if timer_running:
        messagebox.showwarning("Warning", "Timer sudah berjalan!")
        return
    
    try:
        timer_seconds = int(timer_minutes_spinbox.get()) * 60 + int(timer_secs_spinbox.get())
        if timer_seconds <= 0:
            messagebox.showerror("Error", "Masukkan waktu yang valid!")
            return
    except ValueError:
        messagebox.showerror("Error", "Input harus berupa angka!")
        return
    
    timer_running = True
    timer_status.config(text="⏱ TIMER BERJALAN", fg="#00ff00")
    timer_start_btn.config(state=DISABLED, bg="#555555")
    timer_stop_btn.config(state=NORMAL, bg="#ff4444")
    timer_minutes_spinbox.config(state=DISABLED)
    timer_secs_spinbox.config(state=DISABLED)
    
    timer_thread = Thread(target=timer_loop, daemon=True)
    timer_thread.start()

def timer_loop():
    global timer_running, timer_seconds
    
    while timer_running and timer_seconds > 0:
        mins, secs = divmod(timer_seconds, 60)
        timer_display.config(text=f"{mins:02d}:{secs:02d}")
        time.sleep(1)
        timer_seconds -= 1
    
    if timer_seconds == 0 and timer_running:
        timer_display.config(text="00:00")
        messagebox.showinfo("⏱ TIMER!", "Waktu timer habis!")
        
        # Play sound multiple times
        for i in range(5):
            if os.path.exists("sound.wav"):
                winsound.PlaySound("sound.wav", winsound.SND_ASYNC)
            else:
                # Beep dengan pola berbeda untuk timer
                winsound.Beep(800, 300)   # 800 Hz, 300ms
                time.sleep(0.2)
                winsound.Beep(1000, 300)  # 1000 Hz, 300ms
                time.sleep(0.2)
                winsound.Beep(1200, 300)  # 1200 Hz, 300ms
        
        timer_running = False
        timer_status.config(text="⏹ TIMER SELESAI", fg="#ffaa00")
        timer_start_btn.config(state=NORMAL, bg="#4CAF50")
        timer_stop_btn.config(state=DISABLED, bg="#555555")
        timer_minutes_spinbox.config(state=NORMAL)
        timer_secs_spinbox.config(state=NORMAL)

def stop_timer_func():
    global timer_running
    timer_running = False
    timer_display.config(text="00:00")
    timer_status.config(text="⏹ TIMER DIMATIKAN", fg="#ffaa00")
    timer_start_btn.config(state=NORMAL, bg="#4CAF50")
    timer_stop_btn.config(state=DISABLED, bg="#555555")
    timer_minutes_spinbox.config(state=NORMAL)
    timer_secs_spinbox.config(state=NORMAL)

def update_current_time():
    current = datetime.datetime.now().strftime("%H:%M:%S")
    current_time_label.config(text=current)
    root.after(1000, update_current_time)

# ===== CURRENT TIME =====
current_time_label = Label(root, text="00:00:00", font=("Courier", 28, "bold"), 
                           fg="#00ff88", bg="#1a1a2e", pady=10)
current_time_label.pack()

# ===== ALARM SECTION =====
alarm_frame = LabelFrame(root, text="⏰ ALARM CLOCK", font=("Helvetica", 11, "bold"), 
                         fg="#00ff88", bg="#16213e", padx=15, pady=10)
alarm_frame.pack(pady=8, padx=15, fill=X)

# Spinbox time input
time_input = Frame(alarm_frame, bg="#16213e")
time_input.pack(pady=10)

Label(time_input, text="Set Alarm:", font=("Helvetica", 10), fg="#ffffff", bg="#16213e").pack(side=LEFT, padx=5)

hour_spinbox = Spinbox(time_input, from_=0, to=23, width=2, font=("Courier", 16, "bold"), 
                       justify=CENTER, bg="#2a2a4e", fg="#ff6b6b", bd=0, highlightthickness=0)
hour_spinbox.delete(0, END)
hour_spinbox.insert(0, "00")
hour_spinbox.pack(side=LEFT, padx=2)

Label(time_input, text=":", font=("Courier", 16, "bold"), fg="#ff6b6b", bg="#16213e").pack(side=LEFT)

minute_spinbox = Spinbox(time_input, from_=0, to=59, width=2, font=("Courier", 16, "bold"), 
                         justify=CENTER, bg="#2a2a4e", fg="#ff6b6b", bd=0, highlightthickness=0)
minute_spinbox.delete(0, END)
minute_spinbox.insert(0, "00")
minute_spinbox.pack(side=LEFT, padx=2)

Label(time_input, text=":", font=("Courier", 16, "bold"), fg="#ff6b6b", bg="#16213e").pack(side=LEFT)

second_spinbox = Spinbox(time_input, from_=0, to=59, width=2, font=("Courier", 16, "bold"), 
                         justify=CENTER, bg="#2a2a4e", fg="#ff6b6b", bd=0, highlightthickness=0)
second_spinbox.delete(0, END)
second_spinbox.insert(0, "00")
second_spinbox.pack(side=LEFT, padx=2)

alarm_btn_frame = Frame(alarm_frame, bg="#16213e")
alarm_btn_frame.pack(pady=8)

set_button = Button(alarm_btn_frame, text="SET", font=("Helvetica", 10, "bold"), 
                    command=start_alarm, bg="#4CAF50", fg="white", padx=15, pady=5)
set_button.pack(side=LEFT, padx=5)

stop_button = Button(alarm_btn_frame, text="STOP", font=("Helvetica", 10, "bold"), 
                     command=stop_alarm_func, bg="#555555", fg="white", padx=15, pady=5, state=DISABLED)
stop_button.pack(side=LEFT, padx=5)

status_label = Label(alarm_frame, text="⏹ ALARM DIMATIKAN", font=("Helvetica", 9, "bold"), 
                     fg="#ffaa00", bg="#16213e")
status_label.pack(pady=5)

# ===== TIMER SECTION =====
timer_frame = LabelFrame(root, text="⏱ TIMER", font=("Helvetica", 11, "bold"), 
                         fg="#00ff88", bg="#16213e", padx=15, pady=10)
timer_frame.pack(pady=8, padx=15, fill=X)

timer_display = Label(timer_frame, text="00:00", font=("Courier", 32, "bold"), 
                      fg="#ff6b6b", bg="#16213e", pady=8)
timer_display.pack()

timer_input = Frame(timer_frame, bg="#16213e")
timer_input.pack()

Label(timer_input, text="Menit:", font=("Helvetica", 9), fg="#ffffff", bg="#16213e").pack(side=LEFT, padx=5)
timer_minutes_spinbox = Spinbox(timer_input, from_=0, to=59, width=3, font=("Helvetica", 10), 
                                justify=CENTER, bg="#2a2a4e", fg="#00ff88", bd=0, highlightthickness=0)
timer_minutes_spinbox.delete(0, END)
timer_minutes_spinbox.insert(0, "01")
timer_minutes_spinbox.pack(side=LEFT, padx=2)

Label(timer_input, text="Detik:", font=("Helvetica", 9), fg="#ffffff", bg="#16213e").pack(side=LEFT, padx=5)
timer_secs_spinbox = Spinbox(timer_input, from_=0, to=59, width=3, font=("Helvetica", 10), 
                             justify=CENTER, bg="#2a2a4e", fg="#00ff88", bd=0, highlightthickness=0)
timer_secs_spinbox.delete(0, END)
timer_secs_spinbox.insert(0, "00")
timer_secs_spinbox.pack(side=LEFT, padx=2)

timer_btn_frame = Frame(timer_frame, bg="#16213e")
timer_btn_frame.pack(pady=8)

timer_start_btn = Button(timer_btn_frame, text="START", font=("Helvetica", 10, "bold"), 
                         command=start_timer, bg="#4CAF50", fg="white", padx=15, pady=5)
timer_start_btn.pack(side=LEFT, padx=5)

timer_stop_btn = Button(timer_btn_frame, text="STOP", font=("Helvetica", 10, "bold"), 
                        command=stop_timer_func, bg="#555555", fg="white", padx=15, pady=5, state=DISABLED)
timer_stop_btn.pack(side=LEFT, padx=5)

timer_status = Label(timer_frame, text="⏹ TIMER DIMATIKAN", font=("Helvetica", 9, "bold"), 
                     fg="#ffaa00", bg="#16213e")
timer_status.pack(pady=5)

# Start updating current time
update_current_time()

# Execute Tkinter
root.mainloop()
