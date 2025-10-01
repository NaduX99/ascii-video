import cv2
import numpy as np
import os
import time
import shutil

# Simplified ASCII characters for clearer display
ASCII_CHARS = "@%#*+=-:. "  # dark -> light

def get_terminal_size():
    """Get terminal size (columns, rows)."""
    size = shutil.get_terminal_size((120, 40))  # fallback
    return size.columns, size.lines

def resize_frame(frame, new_width=None):
    """Resize frame keeping aspect ratio."""
    term_width, term_height = get_terminal_size()
    if new_width is None:
        new_width = min(200, term_width)  # max width for clarity

    height, width = frame.shape
    aspect_ratio = height / width
    new_height = int(aspect_ratio * new_width * 0.55)  # fix terminal aspect

    if new_height > term_height - 2:
        new_height = term_height - 2

    resized_frame = cv2.resize(frame, (new_width, new_height))
    return resized_frame

def pixels_to_ascii(frame):
    """Convert pixel values to ASCII chars."""
    frame = frame.astype(np.float32)
    normalized = (frame - frame.min()) / (frame.max() - frame.min() + 1e-6)
    indices = (normalized * (len(ASCII_CHARS) - 1)).astype(np.int32)
    ascii_img = "\n".join("".join(ASCII_CHARS[i] for i in row) for row in indices)
    return ascii_img

def main(video_file):
    cap = cv2.VideoCapture(video_file)
    if not cap.isOpened():
        print("❌ Error: Could not open video.")
        return

    fps = cap.get(cv2.CAP_PROP_FPS)
    delay = 0.6 / fps if fps > 0 else 0.03  # sync playback with video FPS

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            gray_frame = resize_frame(gray_frame)

            ascii_img = pixels_to_ascii(gray_frame)

            os.system("cls" if os.name == "nt" else "clear")
            print(ascii_img)

            time.sleep(delay)  # ensure normal video speed

    except KeyboardInterrupt:
        print("\n⏹️ Stopped by user.")
    finally:
        cap.release()

if __name__ == "__main__":
    video_file = r"C:\Users\ASUS\Desktop\py\ben11.mp4"
    main(video_file)
