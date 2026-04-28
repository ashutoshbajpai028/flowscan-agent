# FlowScan

FlowScan is an AI-powered CLI agent that analyzes product video recordings (screen recordings), extracts meaningful UI transitions, uses Google Gemini's multimodal vision to identify user interactions, and maps them directly to your backend service events. It automatically generates exhaustive user flow combinations and visualizes them.

## 🚀 Features
- **Smart Token Optimization**: Uses OpenCV and perceptual hashing (pHash) to analyze videos locally and discard static frames, extracting only frames where meaningful UI transitions occur.
- **Multimodal AI Extraction**: Uses Google `gemini-2.5-flash` to analyze the UI frames and output structured JSON interactions (actions, UI elements, screen states).
- **Service/Events Mapping**: Takes a `.csv` mapping sheet of your backend events and fuzzy matches visual UI clicks to their corresponding backend services and success/failure states.
- **Scenario Combination Graphing**: Generates all valid paths using `NetworkX` graph traversal.
- **Auto-Documentation**: Automatically outputs Mermaid.js flow diagrams and JSON matrices for scenarios, unmapped actions, and mapping gaps.

## ⚙️ Installation

1. Clone this repository (or copy the directory).
2. Ensure you have Python 3.9+ installed.
3. It is recommended to use a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```
4. Install the tool globally/in your environment:
   ```bash
   pip install -e .
   ```

## 🔑 Setup
You must set your Google Gemini API key as an environment variable before running the tool. You can get one for free from Google AI Studio.
```bash
export GEMINI_API_KEY="your_api_key_here"
```

## 🎮 Usage

You can run `flowscan` from anywhere on your terminal.

### 1. Vision-Based Analysis (From Video)
**Requires a video and events CSV sheet:**
```bash
flowscan analyze --video /path/to/recording.mov --events /path/to/events.csv
```

### 2. Theoretical Scenario Generation (No Video Required)
You can automatically generate exhaustive user flows and cross-combinations for every single service defined in your Events CSV. This mathematically maps out every potential path based purely on your tracking sheet rules!
```bash
flowscan generate-theoretical --events /path/to/events.csv
```

**Customizing Output Directory:**
```bash
flowscan analyze --video /path/to/recording.mov --events /path/to/events.csv --output-dir ./my-reports
```

### Required Inputs
- `--video`: Path to your `.mp4` or `.mov` product screen recording.
- `--events`: Path to your `.csv` file detailing your event mappings.

The `.csv` should ideally contain columns like: `UI Label`, `Event Name`, `Service Slug`, `Success Comment`, `Failure Comment`.

### Outputs Generated
All outputs are saved in `./flowscan-output` (or your defined directory):
- `frames/`: Directory containing the locally extracted minimal UI transition frames.
- `raw_interactions.json`: The direct JSON output from Gemini Vision.
- `mapped_flows.json`: The interactions enriched with data from your `.csv`.
- `gaps.json`: Any UI interactions caught in the video that aren't represented in your `.csv` sheet.
- `scenarios.json`: All possible cross-combinations of paths found.
- `flow_diagram.md`: A Mermaid diagram visualization of the graph.
