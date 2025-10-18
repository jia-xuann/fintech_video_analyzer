import os
import wave
from google.cloud import speech
from google.protobuf.json_format import MessageToJson

# -------------------------- SETUP --------------------------
# This section configures the environment for the Google Cloud client.
# Set the environment variable to point to your API key file.
# The Google Cloud client libraries automatically use this variable for authentication.

try:
    os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = 'api-key.json'
    # Instantiates the Speech-to-Text client
    client = speech.SpeechClient()
except Exception as e:
    print("Error initializing Google Cloud client. Make sure 'api-key.json' is in the correct directory.")
    print(f"Error details: {e}")
    exit() # Exit the script if the client can't be created.

# -------------------------- CORE FUNCTIONS --------------------------

def transcribe_and_save_raw(audio_filepath):
    """
    Transcribes a single audio file and saves the complete, raw API response
    as a JSON file.
    """
    if not os.path.exists(audio_filepath):
        print(f"Error: Input audio file not found at '{audio_filepath}'")
        return

    print("-" * 50)
    print(f"Processing file: {audio_filepath}")

    try:
        with wave.open(audio_filepath, 'rb') as wf:
            sample_rate = wf.getframerate()
        
        with open(audio_filepath, "rb") as audio_file:
            content = audio_file.read()

        audio = speech.RecognitionAudio(content=content)
        config = speech.RecognitionConfig(
            encoding=speech.RecognitionConfig.AudioEncoding.LINEAR16,
            sample_rate_hertz=sample_rate,
            language_code="en-US",
        )

        print("Sending audio to Google Cloud for transcription...")
        response = client.recognize(config=config, audio=audio)
        print("Raw response received.")

    except Exception as e:
        print(f"An error occurred during transcription: {e}")
        return

    # The 'response' object is a protobuf message. We convert it to a JSON string.
    json_response = MessageToJson(response._pb)

    # Dynamically create the output filename by replacing .wav with .json
    base_name = os.path.splitext(audio_filepath)[0]
    output_filepath = base_name + ".json"

    try:
        with open(output_filepath, 'w', encoding='utf-8') as f:
            f.write(json_response)
        print(f"✅ Raw API response successfully saved to: {output_filepath}")
        print("-" * 50)

    except Exception as e:
        print(f"Error saving the JSON response file: {e}")

# ------------------------- MAIN EXECUTION BLOCK --------------------------
if __name__ == "__main__":
    audio_to_process = 'results/audio.wav'
    transcribe_and_save_raw(audio_to_process)