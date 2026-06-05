from google import genai
import visual_agent
import audio_agent
import text_agent
import os
import time  # <-- We need this to add pauses!

# Initialize the Gemini Client
client = genai.Client()

def run_smart_garage_diagnostics(image_path, audio_path, pdf_path):
    print("🚀 Starting Smart Garage Mechanic System...\n")
    
    # 1. Trigger the Visual Agent
    vision_report = visual_agent.analyze_machine_image(image_path)
    
    print("⏳ Pausing for 10 seconds to respect API speed limits...")
    time.sleep(10)
    
    # 2. Trigger the Audio Agent
    audio_report = audio_agent.analyze_machine_audio(audio_path)
    
    print("⏳ Pausing for 10 seconds to respect API speed limits...")
    time.sleep(10)
    
    # 3. Trigger the Text Agent
    search_query = "gear failure, friction limits, and tension recalibration"
    manual_report = text_agent.search_manual(pdf_path, search_query)
    
    print("⏳ Pausing for 10 seconds to respect API speed limits...")
    time.sleep(10)
    
    print("\n🧠 All sub-agents have reported back. The Manager is fusing the data...\n")
    
    # 4. The Synthesis Prompt
    synthesis_prompt = f"""
    You are the Master AI Mechanic. You must combine the findings from your three specialized diagnostic agents below:
    
    --- VISUAL ANALYSIS ---
    {vision_report}
    
    --- AUDIO ANALYSIS ---
    {audio_report}
    
    --- TECHNICAL MANUAL SEARCH ---
    {manual_report}
    
    Your task:
    1. Connect the dots: Explain exactly how the visual damage (shattered gear/levers) and the audio anomalies (grinding/friction) are linked.
    2. Provide a unified diagnosis of why the machine failed.
    3. Output a simple, strictly formatted, step-by-step repair guide utilizing the exact specifications (like the 50 Newton limit) pulled from the technical manual.
    """
    
    # Generate the final Master Report
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=synthesis_prompt
    )
    
    print("==================================================")
    print("🛠️ OFFICIAL DIAGNOSTIC & REPAIR GUIDE")
    print("==================================================")
    print(response.text)

# --- Execution Block ---
if __name__ == "__main__":
    img = "broken_gear.jpg"
    aud = "grinding.wav"
    doc = "manual.pdf"
    
    # Check if all files exist before running
    if os.path.exists(img) and os.path.exists(aud) and os.path.exists(doc):
        run_smart_garage_diagnostics(img, aud, doc)
    else:
        print("⚠️ Missing files! Ensure broken_gear.jpg, grinding.wav, and manual.pdf are all in the folder.")