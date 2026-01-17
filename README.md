# JARVIS - AI Assistant System

A sophisticated AI assistant system inspired by Iron Man's JARVIS, featuring voice recognition, text-to-speech, and a modern web interface.

## Features

✨ **Modern Web Interface** - Beautiful dark-themed UI with real-time interactions  
🎤 **Voice Input** - Speak commands using speech recognition  
🔊 **Voice Output** - JARVIS responds with text-to-speech synthesis  
💬 **Chat Interface** - Interactive conversation with command history  
⏰ **System Monitoring** - Real-time status, time, and date information  
🌐 **Internet Access** - Search the web, get weather, news, and Wikipedia info  
🎯 **Wake Word Detection** - Say "Hey Aria" for hands-free interaction  
🚀 **Fast & Responsive** - Built with Flask backend and modern JavaScript frontend

## Project Structure

```
Aria/
├── backend/
│   ├── app.py              # Flask backend with JARVIS AI
│   └── requirements.txt     # Python dependencies
├── frontend/
│   ├── index.html          # Main web interface
│   ├── style.css           # Modern styling
│   └── script.js           # Frontend logic
└── README.md               # This file
```

## Installation

### 1. Install Python Dependencies

```bash
cd backend
pip install -r requirements.txt
```

**Note:** If you encounter issues with `pyaudio`, you may need to install it separately:
- **Windows**: `pip install pipwin` then `pipwin install pyaudio`
- **macOS**: `brew install portaudio` then `pip install pyaudio`
- **Linux**: `sudo apt-get install portaudio19-dev` then `pip install pyaudio`

### 2. Start the Backend Server

```bash
cd backend
python app.py
```

The server will start at `http://127.0.0.1:5000`

### 3. Open the Frontend

Open `frontend/index.html` in your web browser, or serve it with a local server:

```bash
# Using Python 3
python -m http.server 8000 --directory frontend

# Then visit: http://localhost:8000
```

## Usage

### Text Commands

Simply type your command in the input field and press Enter or click Send:
- `hello` - Greet JARVIS
- `what time is it` - Ask for current time
- `what is today's date` - Ask for current date
- `status` - Check system status
- `help` - Get assistance options
- `bye` - Say goodbye

### Voice Commands

1. Click the **🎤 Listen** button
2. Speak your command clearly
3. JARVIS will process and respond

### Enable Speech Output

1. Click the **🔊 Speak** button to toggle speech
2. The button will highlight when active
3. JARVIS will respond using text-to-speech

### Clear Chat

Click the **Clear** button to reset the chat history

## API Endpoints

### POST `/api/command`
Send a text command to JARVIS

**Request:**
```json
{
  "command": "hello",
  "speak": false
}
```

**Response:**
```json
{
  "command": "hello",
  "response": "Good day, sir. How may I be of service?",
  "timestamp": "2024-01-14T10:30:00.000000"
}
```

### POST `/api/listen`
Capture voice input using speech recognition

**Response:**
```json
{
  "heard": "what time is it",
  "response": "The current time is 10:30:45",
  "timestamp": "2024-01-14T10:30:00.000000"
}
```

### POST `/api/speak`
Convert text to speech

**Request:**
```json
{
  "text": "Good morning"
}
```

### GET `/api/info`
Get JARVIS system information

### GET `/api/help`
Get list of available commands

## Customization

### Add New Commands

Edit `backend/app.py` in the `JarvisAI` class:

```python
self.responses = {
    'hello': "Good day, sir. How may I be of service?",
    'your_command': "JARVIS's response here",
    # Add more...
}
```

### Customize Voice

In `backend/app.py`, adjust engine properties:

```python
engine.setProperty('rate', 150)      # Speech speed (50-300)
engine.setProperty('volume', 0.9)    # Volume (0.0-1.0)
```

### Modify UI Theme

Edit `frontend/style.css` and adjust the CSS variables:

```css
:root {
    --primary: #1a1a2e;
    --highlight: #e94560;
    --success: #00d4ff;
    /* etc... */
}
```

## Troubleshooting

### Backend Connection Error

- Ensure the Flask server is running: `python backend/app.py`
- Check that port 5000 is not in use
- Allow firewall access to localhost

### Speech Recognition Not Working

- Check microphone permissions in your OS
- Install required audio libraries (see Installation)
- Test microphone with system settings

### Text-to-Speech Issues

- Ensure speakers are connected and volume is up
- Check `pyttsx3` is properly installed
- Try adjusting speech rate and volume in `app.py`

## Requirements

- Python 3.7+
- Flask 2.3.3
- SpeechRecognition 3.10.0
- pyttsx3 2.90
- Modern web browser with JavaScript enabled

## License

Created for personal use. Feel free to customize and extend!

## About JARVIS

JARVIS (Just A Rather Very Intelligent System) is inspired by Tony Stark's AI from Marvel's Iron Man. This implementation provides a modern, interactive AI assistant experience with voice capabilities.

---

**Status:** Online and ready to assist! 🤖
