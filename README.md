# ⏰ Alarm Clock & Timer

A simple yet powerful Alarm Clock and Timer application built with Python using Tkinter. Features a real-time digital clock and comes equipped with alarm and timer functionality with sound notifications.

## 🎯 Key Features

- **⏰ Alarm Clock** - Set alarms with specific hours, minutes, and seconds
- **⏱ Timer** - Countdown timer with minute and second input
- **🕐 Digital Clock** - Displays current time in real-time
- **🔔 Sound Notifications** - Alarm and timer will sound when finished
- **🎨 Dark Mode UI** - Modern interface with a dark theme that's easy on the eyes
- **📱 Easy Control** - Spinbox (scroll) for easy time adjustment

## 📋 Requirements

- Python 3.6+
- Tkinter (included in standard Python)
- Windows OS (uses `winsound` module)

## 🚀 How to Run

1. **Clone or download the project**

   ```bash
   cd "c:\Users\ASUS\Documents\python\python-mini-projects-master\python-mini-projects-master\projects\Alarm and Timer"
   ```

2. **Run the program**

   ```bash
   python alarm_timer_clock.py
   ```

3. **Application will open**
   - Digital clock will automatically display current time

## 📖 Usage Guide

### Using Alarm Clock

1. **Set alarm time** - Use spinbox (scroll) to set hours, minutes, and seconds
   - Hours: 0-23 (24-hour format)
   - Minutes: 0-59
   - Seconds: 0-59

2. **Click "SET" button** - Alarm will activate and wait for the specified time

3. **When time arrives:**
   - A popup dialog will appear
   - Alarm will sound (alternating beeps or custom sound if available)
   - Status changes to "✓ ALARM FINISHED"

4. **Stop alarm** - Click "STOP" button before the time arrives

### Using Timer

1. **Set timer duration** - Use spinbox to set minutes and seconds
   - Minutes: 0-59
   - Seconds: 0-59

2. **Click "START" button** - Timer will begin countdown

3. **Monitor countdown** - Remaining time is displayed in the center of the screen

4. **When time is up:**
   - Popup dialog will appear: "⏱ TIMER! Time's up!"
   - Alarm will sound with a different pattern (3 different tones)
   - Status changes to "⏹ TIMER FINISHED"

5. **Stop timer** - Click "STOP" button anytime

## 🎵 Sound Notifications

### Default Sound (Built-in)

- **Alarm**: Beep at 1000Hz and 1200Hz alternating 5 times
- **Timer**: Beep at 800Hz, 1000Hz, 1200Hz alternating 5 times

### Custom Sound

To use a custom audio file:

1. Prepare an audio file in **WAV** format (e.g., `notification.wav`)
2. Place the file in the same folder as `alarm_timer_clock.py`
3. Rename the file to `sound.wav`
4. Restart the application

## 🎨 Interface Overview

```
┌─────────────────────────────────────┐
│       00:00:00 (Real-time Clock)    │
├─────────────────────────────────────┤
│ ⏰ ALARM CLOCK                      │
│ Set Alarm: [00]:[00]:[00]           │
│  [SET]  [STOP]                      │
│ ⏹ ALARM STOPPED                     │
├─────────────────────────────────────┤
│ ⏱ TIMER                             │
│         00:00 (Countdown)           │
│ Minutes: [01]  Seconds: [00]        │
│ [START]  [STOP]                     │
│ ⏹ TIMER STOPPED                     │
└─────────────────────────────────────┘
```

## 🎮 UI Controls

| Element      | Function                                |
| ------------ | --------------------------------------- |
| Spinbox      | Scroll up/down or click to change value |
| SET Button   | Activate alarm                          |
| STOP Button  | Deactivate alarm or timer               |
| START Button | Begin timer countdown                   |
| Status Label | Displays current alarm/timer status     |

## ⚙️ Code Structure

- **Global Variables** - Store alarm and timer state
- **Alarm Functions** - `start_alarm()`, `stop_alarm_func()`, `alarm_loop()`
- **Timer Functions** - `start_timer()`, `stop_timer_func()`, `timer_loop()`
- **UI Setup** - Create all GUI elements with Tkinter
- **Threading** - Use threads for alarm/timer to keep UI responsive

## 🐛 Troubleshooting

### Program doesn't produce sound?

- Make sure your computer's volume is not muted
- For custom sound, place `sound.wav` file in the same folder
- Use WAV format for best compatibility

### Spinbox can't scroll?

- Click on the spinbox field first
- Use the up/down buttons on the side of the field
- Or type numbers directly

### Alarm doesn't activate at the set time?

- Make sure 24-hour format is correct (00-23)
- Application must remain active (don't minimize)
- Check your system time

## 📝 License

MIT License (Free to use and modify for personal use.)

## 👨‍💻 Author

Built with Python & Tkinter

---

**Note:** This application uses the `winsound` module which is only available on Windows. For Linux/Mac, modification using `pygame` or other audio libraries is required.
