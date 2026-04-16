import datetime
import subprocess

def get_current_time():
    now = datetime.datetime.now()
    return now.strftime("%I:%M %p on %A, %B %d, %Y")

def get_battery_level():
    try:
        output = subprocess.check_output(["pmset", "-g", "batt"]).decode("utf-8")
        if "InternalBattery" in output:
            for word in output.split():
                if "%" in word:
                    return word.strip("%;") + "%"
        return "Unknown"
    except Exception:
        return "Unknown"

def get_active_app():
    try:
        # Uses AppleScript to get the name of the frontmost application
        script = 'tell application "System Events" to get name of first application process whose frontmost is true'
        output = subprocess.check_output(["osascript", "-e", script]).decode("utf-8").strip()
        return output
    except Exception:
        return "Unknown Context"

def get_environment_context():
    """Returns a formatted string representing Marcus's awareness."""
    time_str = get_current_time()
    batt_str = get_battery_level()
    app_str = get_active_app()
    
    context = f"(System Context: Time is {time_str} | Battery at {batt_str} | User is currently looking at {app_str})"
    return context
