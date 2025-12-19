# MTG Arena Screen Reader

## Project Overview
This project is a Python-based tool designed to recognize Magic: The Gathering cards directly from your screen or from images. It utilizes the **Perplexity API** (specifically the `sonar-pro` model) to analyze visual content, identifying card names and their coordinates.

## Key Features
- **Live Screen Capture:** Runs in the background and captures the current screen state when triggered via a hotkey (`Ctrl + Shift + Space`).
- **Image Processing:** Automatically resizes screenshots to FullHD (1920x1080) using high-quality Lanczos filtering to optimize for API processing.
- **AI Analysis:** Sends the visual data to the Perplexity API to extract card names and their specific locations (coordinates) on the screen.

## Getting Started

### Prerequisites
- Python 3.x
- A valid Perplexity API Key

### Installation
1. Install the required Python packages:
   ```bash
   pip install requests keyboard pillow python-dotenv
   ```

2. Configure your environment:
   - Create a `.env` file in the root directory.
   - Add your API key:
     ```env
     PERPLEXITY_API_KEY=your_perplexity_api_key_here
     ```

## Usage

### Interactive Mode (Recommended)
The main script is `kepes.py`. It runs continuously and listens for a specific key combination.

1. **Run the script:**
   ```bash
   python kepes.py
   ```
2. **Trigger capture:**
   - Navigate to your MTG Arena window (or any screen with cards).
   - Press **`Ctrl + Shift + Space`**.
   - The script will capture the screen, process it, and print the identified cards and coordinates to the terminal.
3. **Exit:** Press `Ctrl + C` in the terminal to stop the script.

### Static File Mode (Legacy/Testing)
The file `kepes.txt` contains a Python script (despite the extension) intended for testing with a static image.
- It reads `avatar_lapok.jpg` by default.
- **Note:** It currently contains a hardcoded API key variable. It is recommended to refactor this to use the `.env` file if utilized.

## File Structure
- **`kepes.py`**: The primary application script. Handles hotkeys, screen capture, API communication, and response parsing.
- **`kepes.txt`**: A secondary/test script (Python code) designed to process the static `avatar_lapok.jpg` file.
- **`avatar_lapok.jpg`**: A sample image file used for testing the recognition logic.
- **`.env`**: Configuration file for storing sensitive credentials like the `PERPLEXITY_API_KEY`.
