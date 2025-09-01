import datetime
import os
import cv2
import numpy as np
import pyaudio
import threading
import struct

# Flags
clap_detected = False
running = True

# Audio settings
CHUNK = 1024
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 44100
CLAP_THRESHOLD = 10000  # Adjust based on environment

def detect_clap():
    global clap_detected, running

    audio = pyaudio.PyAudio()
    stream = audio.open(format=FORMAT, channels=CHANNELS,
                        rate=RATE, input=True, frames_per_buffer=CHUNK)

    print("🔊 Listening for claps...")

    while running:
        data = stream.read(CHUNK, exception_on_overflow=False)
        samples = struct.unpack(str(CHUNK) + 'h', data)  # 16-bit

        # Calculate peak volume
        volume = max(abs(sample) for sample in samples)

        if volume > CLAP_THRESHOLD and not clap_detected:
            clap_detected = True
            print("👏 Clap detected!")

    stream.stop_stream()
    stream.close()
    audio.terminate()

def SnapShot():
    global clap_detected, running

    # Start webcam
    camera_snapshot = cv2.VideoCapture(0)
    if not camera_snapshot.isOpened():
        print("❌ Error: Cannot open webcam.")
        return

    print("🎥 Clap to take a photo.")
    print("🔴 Press 'q' to quit.\n")

    # Create output directory
    image_output_path = "Output/Images/"
    os.makedirs(image_output_path, exist_ok=True)

    # Start background thread for clap detection
    threading.Thread(target=detect_clap, daemon=True).start()

    snapshot_count = 0

    while running:
        ret, frame = camera_snapshot.read()
        if not ret:
            print("❌ Failed to grab frame.")
            break

        cv2.imshow("Clap to Snap", frame)

        # When clap is detected, save snapshot
        if clap_detected:
            filename = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S") + ".png"
            filepath = os.path.join(image_output_path, filename)
            cv2.imwrite(filepath, frame)
            snapshot_count += 1
            print(f"📸 Snapshot {snapshot_count} saved: {filepath}")
            clap_detected = False  # Reset for next clap

        # Press 'q' to exit
        key = cv2.waitKey(1) & 0xFF 
        if key == ord('q'):
            print("Exiting...")
            running = False
            break

    camera_snapshot.release()
    cv2.destroyAllWindows()

if __name__ == '__main__':
    SnapShot()