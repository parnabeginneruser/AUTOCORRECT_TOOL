'''import os
from dotenv import load_dotenv
from google import genai

# 1. Load the hidden API key from the .env file
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# 2. Configure the new Gemini Client with your key
client = genai.Client(api_key=api_key)

print("🚀 Environment and Modern Gemini Engine configured successfully!")'''

'''import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# 1. Load environment variables and initialize the modern client
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

# 2. Define the core Autocorrect function
def autocorrect_text(user_text):
    # This system instruction locks Gemini into "Grammarly Mode"
    system_prompt = (
        "You are an expert AI copyeditor and autocorrect assistant. "
        "Your task is to review the user's input text, fix any spelling mistakes, "
        "correct grammatical errors, and improve sentence flow naturally. "
        "CRITICAL: Return ONLY the corrected text. Do not add any greetings, "
        "do not say 'Here is your correction:', and do not explain your changes."
    )
    
    try:
        # Call the modern Gemini 2.5 Flash model
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=user_text,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                temperature=0.2 # Lower temperature makes it strict and accurate
            )
        )
        return response.text.strip()
    except Exception as e:
        return f"❌ Error communicating with AI: {e}"

# 3. Test the function immediately with a messy sentence
if __name__ == "__main__":
    test_sentence = "i has went to teh store yesterday and buyed some apple because i was realy hungery"
    
    print("📝 Original Text: ", test_sentence)
    print("⏳ Processing correction...")
    
    corrected_result = autocorrect_text(test_sentence)
    
    print("\n✨ Corrected Text:")
    print(corrected_result)'''
import os
import gradio as gr
from dotenv import load_dotenv
from google import genai
from google.genai import types

# 1. This for Load Environment & Configure Client
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

# 2. It is for Core Autocorrect Logic (Unchanged)
def autocorrect_text(user_text):
    if not user_text.strip():
        return "Please enter some text to correct."
        
    system_prompt = (
        "You are an expert AI copyeditor and autocorrect assistant. "
        "Your task is to review the user's input text, fix any spelling mistakes, "
        "correct grammatical errors, and improve sentence flow naturally. "
        "CRITICAL: Return ONLY the corrected text. Do not add any greetings, "
        "do not say 'Here is your correction:', and do not explain your changes."
    )
    
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=user_text,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                temperature=0.2
            )
        )
        return response.text.strip()
    except Exception as e:
        return f"❌ Error communicating with AI: {e}"

# 3. Now Build the Gradio Web Interface
with gr.Blocks(theme=gr.themes.Soft()) as app:
    gr.Markdown("# ✨ AI Autocorrect & Grammar Assistant")
    gr.Markdown("Type or paste your messy text below, and the AI will professionally polish it instantly.")
    
    with gr.Row():
        # Left side: For User input
        input_box = gr.Textbox(
            lines=8, 
            placeholder="Type your text here...", 
            label="Original Text"
        )
        # and Right side: For corrcted AI output
        output_box = gr.Textbox(
            lines=8, 
            label="Corrected Text", 
            interactive=False
        )
        
    # Now the time to press The button to trigger the magic
    submit_btn = gr.Button("Polish My Text", variant="primary")
    
    # and now Connect the button to the function
    submit_btn.click(fn=autocorrect_text, inputs=input_box, outputs=output_box)

# 4. NowLaunch the Web App
if __name__ == "__main__":
    print("🌐 Launching Web Interface...")
    app.launch()