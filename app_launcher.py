import subprocess
import webbrowser

def open_app(finger_count):
    apps = {
        1: lambda: webbrowser.open("https://www.youtube.com"),
        2: lambda: subprocess.Popen(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
        3: lambda: subprocess.Popen("calc"),
        4: lambda: subprocess.Popen("explorer"),
        5: lambda: subprocess.Popen("mspaint")
    }

    action = apps.get(finger_count)
    if action:
        try:
            action()
            print(f"[INFO] Action executed for {finger_count} fingers")
        except Exception as e:
            print(f"[ERROR] Could not open app for {finger_count} fingers: {e}")
