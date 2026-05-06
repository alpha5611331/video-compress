"# video-compress

A Python script to compress video files using FFmpeg, reducing file size while maintaining reasonable quality.

## Features

- Compresses video files to reduce size (target: under 99MB)
- Maintains reasonable video quality using optimized FFmpeg parameters
- Outputs compressed file in the same directory with "\_compressed" suffix
- Command-line interface for easy integration

## Requirements

- Python 3.x
- FFmpeg installed on your system (download from [ffmpeg.org](https://ffmpeg.org/download.html))

## Installation

1. Clone or download this repository
2. Set up Python environment (virtual environment recommended)
3. Install FFmpeg if not already installed

## Usage

Run the script with a video file path as argument:

```bash
python video_compress.py path/to/your/video.mp4
```

The compressed video will be saved as `video_compressed.mp4` in the same directory.

## Compression Parameters

The script uses the following FFmpeg settings for optimal compression:

- Video codec: H.264 (libx264)
- CRF: 32 (quality/size balance)
- Preset: medium
- Audio codec: AAC
- Audio bitrate: 128k

These parameters are tuned to reduce file sizes significantly while preserving reasonable quality. For very large input files, you may need to adjust the CRF value higher (e.g., 35-40) for more compression, though this may impact quality.

## Example

````bash
python video_compress.py input_video.mp4
# Output: input_video_compressed.mp4
```"
````
