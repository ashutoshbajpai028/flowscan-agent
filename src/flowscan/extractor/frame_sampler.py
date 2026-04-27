import cv2
import imagehash
from PIL import Image
import os

def extract_meaningful_frames(video_path: str, output_dir: str, threshold: int = 5) -> list:
    """
    Extracts frames only when a significant visual change occurs using pHash.
    threshold: How different the hash needs to be to count as a 'new' UI state.
    """
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise ValueError(f"Could not open video file: {video_path}")

    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_interval = max(int(fps / 2), 1) # Check twice a second

    saved_frames_paths = []
    previous_hash = None
    frame_count = 0
    saved_count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Only process frames at the defined interval to save CPU
        if frame_count % frame_interval == 0:
            # Convert OpenCV frame (BGR) to PIL Image (RGB) for hashing
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            pil_img = Image.fromarray(rgb_frame)
            
            # Calculate perceptual hash
            current_hash = imagehash.phash(pil_img)

            is_meaningful = False
            if previous_hash is None:
                is_meaningful = True # Always save the first frame
            else:
                # Calculate the difference between the current and previous hash
                hash_diff = current_hash - previous_hash
                if hash_diff > threshold:
                    is_meaningful = True

            if is_meaningful:
                # Calculate timestamp
                timestamp_sec = frame_count / fps
                timestamp_str = f"{timestamp_sec:.2f}".replace('.', '_')
                
                output_filename = os.path.join(output_dir, f"frame_{saved_count:04d}_ts_{timestamp_str}.jpg")
                cv2.imwrite(output_filename, frame)
                
                saved_frames_paths.append(output_filename)
                previous_hash = current_hash
                saved_count += 1

        frame_count += 1

    cap.release()
    return saved_frames_paths
