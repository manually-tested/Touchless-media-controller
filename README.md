# Touchless-Media-Controller

## About The Project
The touchless PC media controller is a hardware-software project that uses hand gestures to control media playback and volume.

It uses an ultrasonic sensor connected to an Arduino Uno to detect hand distance.The Arduino sends the information to a Python programm through serial communication (using library PySerial) . Python then uses PyAuotGUI to perform media controls like play/pause and volume adjustment.

## Technologies Used
### Hardware
- Arduino Uno
- HC-SR04 Ultrasonic Sensor Module
### Software
- Arduino IDE
- Python
- PySerial
- PyAutoGUI
- C++
## How It Works
This project turns an HC-SR04 ultrasonic sensor into a touchless media toggle. Wave your hand in front of the sensor (5-15 cm) and the host script sends a Play/Pause media key press or Volume Up/Down commands.
### 1. Distance Measurment
   - The board sends a 10 us HIGH pulse on TRIG (pin 9) to fire an ultrasonic burst.
   - When the wave bounces off your hand, ECHO (pin 10) stays HIGH for the
     round-trip time.
   - pulseIn(ECHO_PIN, HIGH, 30000) measures that pulse with a 30 ms timeout so
     a missed echo does not lock up the loop.
   - Distance is calculated as: (duration * 0.0343) / 2
     (speed of sound in air times time, divided by two for one-way distance).
### 2. Gesture Debouncing (Edge Detection + Cooldown)
   - **Play/Pause Zone** (e.g., 5-15 cm):Raw distance checks alone would spam Play/Pause while your hand stays in
     range.
   - Edge detection (inZone && !handInsideZone) triggers only when your hand
     enters the 5-15 cm window from outside it.
   - COOLDOWN_MS enforces a minimum gap between triggers to ignore reflections
     and sensor jitter.
   - **Volume Adjustment Zone** (e.g., 16-40 cm, or hold-and-move):
     While your hand stays inside the volume range, the board maps distance
     to volume steps (closer = louder, farther = quieter, or vice versa) and
     sends repeated step events at a fixed interval (e.g., every 100-150 ms)
     or prints the raw distance/percent value so the host updates system volume.
### 3. Serial Bridge to Media Keys 
   - Standard boards like Arduino Uno do not act as a USB media keyboard on
     their own, so the sketch prints short commands over USB serial at 9600 baud:
       - "TOGGLE_PLAY_PAUSE" -> pyautogui.press("playpause")
       - "VOL_UP"            -> pyautogui.press("volumeup")
       - "VOL_DOWN"          -> pyautogui.press("volumedown")
     (Alternatively, if sending a numeric distance or "VOL:50", the Python
     script maps it directly to an OS volume level using a library like pycaw
     on Windows, osascript on macOS, or amixer/pactl on Linux.)
### 4. Common Failure Points
   - False triggers: AC draft, curtains, or table-edge bounce (tighten range
     or average multiple readings).
   - Missed waves: angled hand or echo timeout (reposition sensor slightly
     past the desk edge).
   - Double toggles: raise COOLDOWN_MS.
   - - Jumpy volume: raw ultrasonic readings fluctuate slightly (use a 3-5 sample
     moving average or median filter, and ignore changes smaller than 1-2 cm).

## Features

- Touchless media control using hand gestures.
- Play/Pause media playback.
- Increase and decrease system volume.
- Distance-based gesture detection using an ultrasonic sensor.
- Serial communication between Arduino and Python.
- Debouncing logic to prevent repeated commands from being triggered too quickly.
  
#### trying smthing here doc 