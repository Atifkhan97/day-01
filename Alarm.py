import time
from datetime import datetime

# Alarm time सेट करें (HH:MM:SS format)
alarm_time = input("Alarm time set karo (HH:MM:SS): ")

print(f"Alarm set ho gaya hai: {alarm_time}")

while True:
    current_time = datetime.now().strftime("%H:%M:%S")

    if current_time == alarm_time:
        print("⏰ Alarm Baj Gaya! Utho!")
        
        # Beep sound (Windows ke liye)
        try:
            import winsound
            winsound.Beep(1000, 3000)  # Frequency 1000Hz, Duration 3 sec
        except:
            print("\a")  # Alternative beep
        
        break

    time.sleep(1)
