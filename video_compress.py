import sys
import os
import subprocess

def compress_video(input_path):
    if not os.path.exists(input_path):
        print(f"File {input_path} does not exist.")
        return

    dir_name = os.path.dirname(input_path)
    base_name = os.path.basename(input_path)
    name, ext = os.path.splitext(base_name)
    output_path = os.path.join(dir_name, f"{name}_compressed{ext}")

    # FFmpeg command with parameters tuned for reducing size under 99MB while maintaining reasonable quality
    # CRF 32 provides good compression; adjust lower for better quality, higher for smaller size
    command = [
        'ffmpeg',
        '-i', input_path,
        '-vcodec', 'libx264',
        '-crf', '32',
        '-preset', 'medium',
        '-acodec', 'aac',
        '-b:a', '128k',
        output_path
    ]

    try:
        subprocess.run(command, check=True)
        print(f"Compressed video saved to {output_path}")
    except subprocess.CalledProcessError as e:
        print(f"Error compressing video: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python video_compress.py <input_video_path>")
        sys.exit(1)

    input_path = sys.argv[1]
    compress_video(input_path)