import time
import pyautogui
import serial

# ==========================================
# CONFIGURATION SETTINGS
# ==========================================
COM_PORT = "COM7"
BAUD_RATE = 9600

# Safety feature: Prevents PyAutoGUI from losing control of your cursor
pyautogui.FAILSAFE = True

def connect_serial(port, baud):
    """Establishes serial communication with the Arduino."""
    try:
        arduino = serial.Serial(port, baud, timeout=1)
        time.sleep(2)  # Wait for Arduino auto-reset to settle
        print(f"[SUCCESS] Connected to Arduino on {port} at {baud} baud.")
        return arduino
    except serial.SerialException as e:
        print(f"[ERROR] Could not open port {port}: {e}")
        return None

def main():
    arduino = connect_serial(COM_PORT, BAUD_RATE)
    if not arduino:
        return

    print("--- Gesture Controller Active ---")
    print("Move your hand in front of the sensor to trigger actions.")
    print("Press Ctrl+C in the terminal to exit.\n")

    try:
        while True:
            if arduino.in_waiting > 0:
                # Read incoming command and strip all whitespace/hidden characters
                command = arduino.readline().decode("utf-8", errors="ignore").strip()
                
                # DEBUG: This will show you exactly what text string Python received from Arduino
                print(f"[DEBUG RECEIVED]: '{command}'")

                if command == "up":
                    pyautogui.press("volumeup")
                    print(" Action: Volume Up (+)")

                elif command == "down":
                    pyautogui.press("volumedown")
                    print(" Action: Volume Down (-)")

                elif command == "pp":
                    pyautogui.press("playpause")
                    print(" Action: Play / Pause")

            time.sleep(0.01)

    except KeyboardInterrupt:
        print("\n[INFO] Exiting gesture controller...")
    finally:
        arduino.close()
        print("[INFO] Serial connection closed successfully.")

if __name__ == "__main__":
    main()