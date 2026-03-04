import cv2
import os

# ==========================
# CONFIGURATION (EDIT HERE)
# ==========================
VIDEO_PATH = "Downloads/ssali_joshua.mp4"          # Path to your video
OUTPUT_FOLDER = "Downloads/output_frames"   # Folder where frames will be saved
FRAME_INTERVAL = 1                # Save 1 frame every N frames (1 = every frame)


def split_video():
    # Create output folder if it doesn't exist
    if not os.path.exists(OUTPUT_FOLDER):
        os.makedirs(OUTPUT_FOLDER)

    # Open video
    cap = cv2.VideoCapture(VIDEO_PATH)

    if not cap.isOpened():
        print("Error: Cannot open video file.")
        return

    frame_count = 0
    saved_count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        if frame_count % FRAME_INTERVAL == 0:
            filename = os.path.join(
                OUTPUT_FOLDER,
                f"frame_{saved_count:05d}.jpg"
            )
            cv2.imwrite(filename, frame)
            saved_count += 1

        frame_count += 1

    cap.release()
    print(f"Done! Saved {saved_count} frames to '{OUTPUT_FOLDER}'.")


if __name__ == "__main__":
    split_video()