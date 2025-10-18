
import os
from moviepy.editor import VideoFileClip

# --- SCRIPT TO EXTRACT MONO AUDIO FROM VIDEO ---

# Locate the file directory
current_dir = os.path.dirname(os.path.abspath(__file__))

# Define the input video file and output audio file
mp4_file = os.path.join(current_dir, "data/video.mp4")
wav_file = os.path.join(current_dir, "results/audio.wav")

# Create the results directory if it doesn't exist
os.makedirs(os.path.join(current_dir, "results"), exist_ok=True)

print("Loading video file...")
# Load the video clip
video_clip = VideoFileClip(mp4_file)

print("Extracting audio from video...")
# Extract the audio from the video clip
audio_clip = video_clip.audio

# Write the audio to a separate file, forcing it to be mono (1 channel)
# and using the correct codec for Google Speech-to-Text API.
# 'pcm_s16le' is the codec for 16-bit PCM audio, which corresponds to API config's LINEAR16 encoding.
audio_clip.write_audiofile(
    wav_file,
    codec='pcm_s16le',
    ffmpeg_params=["-ac", "1"]
)

# Close the video and audio clips
audio_clip.close()
video_clip.close()

print(f"Mono audio extraction successful! File saved to: {wav_file}")