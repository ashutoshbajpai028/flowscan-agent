import os
import json
from google import genai
from google.genai import types
from PIL import Image

def analyze_frames(frame_paths: list) -> list:
    """
    Sends sequential frames to Gemini to extract user interactions.
    """
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable not set.")
        
    client = genai.Client(api_key=api_key)
    
    prompt = """
You are an AI agent analyzing a sequence of frames from a product screen recording.
Your goal is to extract the user flow and interactions frame by frame.
Identify the screen state, UI element interacted with, action type (click, hover, input, navigate), and the resulting state change.
Return a JSON array of objects with the following schema:
[
  {
    "screen": "Name of the current screen/page",
    "action": "Action taken (e.g., click, type, hover)",
    "element": "The UI element interacted with",
    "result_screen": "The screen/state that appears after the action",
    "timestamp": "Approximate timestamp or frame sequence number"
  }
]
Only return valid JSON. Do not include markdown code blocks like ```json.
"""
    
    contents = [prompt]
    
    # To avoid payload size limits, we should ideally batch or sample further if > 30 frames.
    # The frame sampler should have reduced this to a manageable number (e.g. 25 frames).
    for idx, path in enumerate(frame_paths):
        try:
            img = Image.open(path)
            contents.append(img)
            contents.append(f"Frame {idx}: {os.path.basename(path)}")
        except Exception as e:
            print(f"Error loading {path}: {e}")
            
    print(f"Sending {len(frame_paths)} frames to Gemini Vision...")
    
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=contents,
        config=types.GenerateContentConfig(
            temperature=0.1,
            response_mime_type="application/json"
        )
    )
    
    try:
        interactions = json.loads(response.text)
        return interactions
    except json.JSONDecodeError:
        print("Failed to parse JSON from Gemini. Raw output:")
        print(response.text)
        return []
