from google import genai
import os

# The new SDK automatically picks up the GEMINI_API_KEY
client = genai.Client()

def analyze_machine_audio(audio_path):
    """Uploads and analyzes an audio file for mechanical anomalies and grinding frequencies."""
    print(f"👂 The Listener is processing '{audio_path}'...")
    
    if not os.path.exists(audio_path):
        return f"Error: Could not find the audio file at {audio_path}"

    print("Uploading audio to Gemini API...")
    
    # New syntax for uploading files
    audio_file = client.files.upload(file=audio_path)
    
    prompt = (
        "You are an expert acoustic engineer and mechanical diagnostician. Listen to this machine audio. "
        "Analyze the sound patterns for grinding, clanking, screeching, or uneven cycles. "
        "Describe the likely physical cause (e.g., severe friction, worn bearings, unlubricated gears, or structural jams) "
        "and estimate how it impacts the system's force efficiency."
    )
    
    # Generate the diagnostic report
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=[prompt, audio_file]
    )
    
    # Clean up the file from the cloud after processing
    client.files.delete(name=audio_file.name)
    
    return response.text

# --- Local Testing Block ---
if __name__ == "__main__":
    test_audio = "grinding.wav"
    
    if os.path.exists(test_audio):
         result = analyze_machine_audio(test_audio)
         print("\n--- Audio Analysis Report ---")
         print(result)
    else:
         print(f"⚠️ Test bypassed: Please add an audio file named '{test_audio}' to your folder to run a live test.")