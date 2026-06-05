from google import genai
import os
import PIL.Image

# The new SDK automatically picks up the GEMINI_API_KEY from your command prompt
client = genai.Client()

def analyze_machine_image(image_path):
    """Analyzes the image for mechanical faults and structural integrity."""
    print(f"👁️ The Viewer is scanning '{image_path}'...")
    
    try:
        img = PIL.Image.open(image_path)
    except FileNotFoundError:
        return f"Error: Could not find the image at {image_path}"

    prompt = "You are an expert mechanical diagnostician. Look at the image of the machinery. Classify any levers or simple machines present, analyze the pulley mechanics, and specifically identify any visible wear, misalignment, or areas where excess friction might be causing a loss of applied force."
    
    # Using the updated generation method and newer gemini-2.5-flash model
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=[prompt, img]
    )
    
    return response.text

# --- Local Testing Block ---
if __name__ == "__main__":
    test_image = "broken_gear.jpg"
    
    if os.path.exists(test_image):
         result = analyze_machine_image(test_image)
         print("\n--- Visual Analysis Report ---")
         print(result)
    else:
         print(f"⚠️ Test bypassed: Please add an image named '{test_image}' to your folder to run a live test.")