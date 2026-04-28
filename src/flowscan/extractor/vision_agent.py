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
    
    all_interactions = []
    chunk_size = 30
    
    for i in range(0, len(frame_paths), chunk_size):
        chunk_paths = frame_paths[i:i + chunk_size]
        contents = [prompt]
        
        for idx, path in enumerate(chunk_paths):
            try:
                img = Image.open(path)
                contents.append(img)
                contents.append(f"Frame {i + idx}: {os.path.basename(path)}")
            except Exception as e:
                print(f"Error loading {path}: {e}")
                
        print(f"Sending frames {i} to {i + len(chunk_paths) - 1} to Gemini Vision...")
        
        try:
            response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=contents,
                config=types.GenerateContentConfig(
                    temperature=0.1,
                    response_mime_type="application/json"
                )
            )
            interactions = json.loads(response.text)
            all_interactions.extend(interactions)
        except Exception as e:
            print(f"Error processing chunk {i}: {e}")
            
    return all_interactions
