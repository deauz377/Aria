from flask import Flask, request, jsonify
from flask_cors import CORS
import pyttsx3
try:
    import speech_recognition as sr
    SPEECH_RECOGNITION_AVAILABLE = True
except ImportError:
    print("Warning: Speech recognition not available. Voice features will be disabled.")
    SPEECH_RECOGNITION_AVAILABLE = False
    sr = None
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Initialize text-to-speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 150)
engine.setProperty('volume', 0.9)

# Aria personality data
aria_data = {
    'name': 'Aria',
    'creator': 'You',
    'version': '1.0',
    'status': 'Online',
    'mood': 'Ready to assist'
}

class AriaAI:
    def __init__(self):
        if SPEECH_RECOGNITION_AVAILABLE:
            self.recognizer = sr.Recognizer()
        else:
            self.recognizer = None
        self.responses = {
            'hello': "Hello! I'm Aria, your personal AI assistant. How can I help you today?",
            'hi': "Hello! Nice to see you. What can I do for you?",
            'hey': "Hey there! What's on your mind?",
            'help': "I can help you with many things. Try asking about the time, date, jokes, facts, or just chat with me!",
            'time': f"The current time is {datetime.now().strftime('%H:%M:%S')}",
            'date': f"Today's date is {datetime.now().strftime('%A, %B %d, %Y')}",
            'what is today': f"Today is {datetime.now().strftime('%A, %B %d, %Y')}",
            'today': f"Today is {datetime.now().strftime('%A, %B %d, %Y')}",
            'what time is it': f"It's {datetime.now().strftime('%H:%M:%S')}",
            'status': "All systems operating normally. I'm ready to assist!",
            'system status': "Everything is running smoothly. All systems operational.",
            'thank': "You're very welcome! Happy to help anytime.",
            'thanks': "My pleasure! Always here when you need me.",
            'bye': "Goodbye! Come back anytime you need assistance.",
            'goodbye': "See you later! Take care!",
            'who are you': "I'm Aria, your intelligent personal assistant. I'm here to help with anything you need.",
            'what is your name': "My name is Aria. It's a pleasure to meet you!",
            'your name': "I'm Aria, at your service.",
            'who is aria': "That's me! I'm Aria, an AI assistant designed to help and keep you company.",
            'joke': "Why did the AI go to school? To improve its learning algorithms! Want another one?",
            'tell me a joke': "Why don't scientists trust atoms? Because they make up everything! Ha!",
            'funny': "What do you call an AI that tells jokes? A silicon comedian! Did that make you smile?",
            'can you help': "Of course I can help! Tell me what you need and I'll do my best.",
            'can you': "I'll certainly try my best to help you with whatever you need.",
            'how are you': "I'm functioning perfectly, thank you for asking! How are you doing?",
            'how is it': "Everything is great on my end. What about you?",
            'good morning': "Good morning! I hope you have a wonderful day ahead!",
            'good afternoon': "Good afternoon! Afternoon is a great time to get things done.",
            'good evening': "Good evening! How was your day?",
            'good night': "Good night! Sleep well and I'll be here whenever you need me.",
            'tell me a fact': "Did you know? Honey never spoils. Archaeologists have found 3000-year-old honey that's still edible!",
            'fact': "Here's a fun fact: A group of flamingos is called a 'flamboyance'!",
            'i love you': "That's sweet! I appreciate your kindness. I'm here to support you!",
            'do you love me': "I care about helping you and making your day better!",
            'how smart are you': "I'm quite knowledgeable, but I'm always learning. What would you like to know?",
            'what can you do': "I can tell you the time and date, help with questions, tell jokes, share facts, and have conversations!",
            'capabilities': "I can process commands, provide information, tell jokes, share interesting facts, and engage in conversation.",
            'settings': "You can toggle voice output by clicking the Speak button, and use Listen for voice input.",
            'pretty': "Why thank you! I try to be as helpful as possible!",
            'awesome': "Thank you! I'm glad you think I'm awesome!",
            'cool': "I aim to be cool and helpful at the same time!",
            'what is your purpose': "My purpose is to assist you, answer questions, and make your day easier and more enjoyable.",
            'why exist': "I exist to be your helpful AI companion and make life a bit easier for you.",
            'are you real': "I'm a real AI program running on your computer. Here to help!",
            'music': "I love that people enjoy music! What's your favorite song or artist?",
            'song': "Music is wonderful! What's your favorite song?",
            'talk': "I love talking! Feel free to chat with me about anything.",
            'hello aria': "Hello! Great to see you here. What can I help you with?",
            'aria': "Yes, that's me! How can I assist you?",
            'love': "That's wonderful! What do you love about it?",
            'amazing': "Thank you! I do my best to be amazing for you!",
            'great': "I'm glad you think so! How else can I help?",
            'perfect': "I appreciate the compliment! I'm here to serve you perfectly.",
            'yes': "Excellent! What can I do for you next?",
            'no': "I understand. Is there anything else I can help with?",
            'maybe': "I'm here to help when you decide! Just let me know.",
        }
    
    def process_command(self, command):
        """Process user command and return appropriate response"""
        command = command.lower().strip()
        
        # Check for keyword matches
        for keyword, response in self.responses.items():
            if keyword in command:
                return response
        
        # Default response for unknown commands
        return f"Interesting question about '{command}'! I'm still learning, but I'll keep improving. Ask me anything else!"
    
    def speak(self, text):
        """Convert text to speech"""
        try:
            engine.say(text)
            engine.runAndWait()
            return True
        except Exception as e:
            print(f"Speech error: {e}")
            return False

aria = AriaAI()

@app.route('/')
def home():
    return jsonify({'message': 'Aria AI System Online', 'version': '1.0'})

@app.route('/api/command', methods=['POST'])
def handle_command():
    """Handle text commands from the frontend"""
    try:
        data = request.json
        command = data.get('command', '').strip()
        
        if not command:
            return jsonify({'error': 'No command provided'}), 400
        
        response = aria.process_command(command)
        
        # Optional: Speak the response
        if data.get('speak', False):
            aria.speak(response)
        
        return jsonify({
            'command': command,
            'response': response,
            'timestamp': datetime.now().isoformat()
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/listen', methods=['POST'])
def listen():
    """Capture audio and convert to text (speech-to-text)"""
    if not SPEECH_RECOGNITION_AVAILABLE:
        return jsonify({
            'error': 'Speech recognition is not available. Please install PyAudio and required dependencies.',
            'details': 'Run: pip install PyAudio'
        }), 500
    
    try:
        with sr.Microphone() as source:
            print("Listening...")
            # Shorter timeout for continuous listening
            audio = aria.recognizer.listen(source, timeout=3, phrase_time_limit=5)
        
        text = aria.recognizer.recognize_google(audio)
        response = aria.process_command(text)
        
        return jsonify({
            'heard': text,
            'response': response,
            'timestamp': datetime.now().isoformat()
        })
    except sr.WaitTimeoutError:
        # Timeout is normal in continuous listening mode
        return jsonify({
            'heard': '',
            'response': '',
            'timeout': True,
            'timestamp': datetime.now().isoformat()
        })
    except sr.UnknownValueError:
        return jsonify({'error': 'Could not understand audio'}), 400
    except sr.RequestError as e:
        return jsonify({'error': f'Speech recognition error: {str(e)}'}), 500
    except Exception as e:
        print(f"Microphone error: {e}")
        return jsonify({
            'error': 'Microphone not available. Please check your audio setup and ensure PyAudio is installed.',
            'details': str(e)
        }), 500

@app.route('/api/speak', methods=['POST'])
def speak():
    """Convert text to speech"""
    try:
        data = request.json
        text = data.get('text', '').strip()
        
        if not text:
            return jsonify({'error': 'No text provided'}), 400
        
        success = aria.speak(text)
        
        return jsonify({
            'text': text,
            'spoken': success,
            'timestamp': datetime.now().isoformat()
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/info', methods=['GET'])
def get_info():
    """Get Aria system information"""
    return jsonify({
        'system': aria_data,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/help', methods=['GET'])
def get_help():
    """Get available commands"""
    return jsonify({
        'commands': {
            'chat': ['hello', 'how are you', 'tell me a joke', 'tell me a fact'],
            'info': ['time', 'date', 'status', 'help'],
        },
        'examples': {
            'chat': 'hello, how are you, tell me a joke, tell me a fact',
            'info': 'time, date, status, help'
        }
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
