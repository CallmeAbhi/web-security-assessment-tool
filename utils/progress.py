import time

def show_progress(current, total, message):
    percent = int((current / total) * 100)
    filled = int(percent / 5)
    bar = "█" * filled + "░" * (20 - filled)
    print(f"\n[{bar}] {percent}%")
    print(message)
    time.sleep(0.3)