import sounddevice as sd
import numpy as np
import time
import webbrowser
import threading

# SETTINGS
SAMPLE_RATE = 44100
DURATION = 2
THRESHOLD = 0.6
CONFIRMATION_TIME = 5  # seconds

# Emergency contact
phone_number = "+919876543210"

def detect_sound():
    print("🎤 Listening for danger sounds...")

    while True:
        recording = sd.rec(int(DURATION * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=1)
        sd.wait()

        volume_norm = np.linalg.norm(recording) / len(recording)

        if volume_norm > THRESHOLD:
            print("⚠️ Loud dangerous sound detected!")

            # Start 5-second timer for automatic trigger
            timer = threading.Timer(CONFIRMATION_TIME, trigger_emergency)
            timer.start()

            # Optional: user can cancel if safe
            safe_input = input(f"Type 'safe' within {CONFIRMATION_TIME} seconds if you are okay: ")
            if safe_input.lower() == "safe":
                timer.cancel()
                print("✅ False alarm cancelled")
            else:
                # If user does not type 'safe', the emergency is triggered automatically
                print("⏳ Time up or unsafe, emergency triggered automatically!")

        time.sleep(1)

def trigger_emergency():
    print("\n🚨 EMERGENCY ALERT ACTIVATED 🚨")

    # Alarm
    for i in range(5):
        print("🔊 ALARM!!!")
        time.sleep(1)

    # Simulated SMS
    print("📩 SMS ALERT SENT")

    # Phone call trigger
    print("📞 Opening phone dialer...")
    webbrowser.open(f"tel:{phone_number}")

    # Location sharing
    location_link = "https://maps.google.com/?q=12.9716,77.5946"
    print("📍 Location shared:", location_link)
    webbrowser.open(location_link)

detect_sound()