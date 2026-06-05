from google import genai
import os

client = genai.Client()

def search_manual(pdf_path, issue_description):
    print(f"📖 The Reader is scanning '{pdf_path}'...")
    
    if not os.path.exists(pdf_path):
        return f"Error: Could not find the PDF manual at {pdf_path}"

    print("Uploading PDF manual to Gemini API...")
    pdf_file = client.files.upload(file=pdf_path)
    
    prompt = (
        f"You are an expert technical documentation reader. Scan this manufacturer's manual "
        f"and find the exact specifications, tension limits, and structural diagrams related to: '{issue_description}'. "
        f"Extract the relevant technical constraints and step-by-step repair guidelines."
    )
    
    # Strictly using the free-tier active model
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=[prompt, pdf_file]
    )
            
    client.files.delete(name=pdf_file.name)
    return response.text

if __name__ == "__main__":
    test_pdf = "manual.pdf"
    test_issue = "pulley misalignment and bent lever arm friction"
    
    if os.path.exists(test_pdf):
         result = search_manual(test_pdf, test_issue)
         print("\n--- Technical Manual Search Result ---")
         print(result)