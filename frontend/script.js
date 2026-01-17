// Configuration - Auto-detect server address
// If running locally, use localhost; if accessed from network, use the server's IP
const API_URL = window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1' 
    ? 'http://localhost:5000' 
    : `http://${window.location.hostname}:5000`;

let speechEnabled = false;
let isListening = false;
let continuousListening = false;
let wakeWordDetected = false;

// DOM Elements
const commandInput = document.getElementById('commandInput');
const sendBtn = document.getElementById('sendBtn');
const micBtn = document.getElementById('micBtn');
const speakBtn = document.getElementById('speakBtn');
const clearBtn = document.getElementById('clearBtn');
const chatDisplay = document.getElementById('chatDisplay');
const systemStatus = document.getElementById('systemStatus');
const currentTime = document.getElementById('currentTime');
const currentDate = document.getElementById('currentDate');

// Event Listeners
document.addEventListener('DOMContentLoaded', initializeJARVIS);
commandInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') sendCommand();
});
sendBtn.addEventListener('click', sendCommand);

// Initialize JARVIS on page load
function initializeJARVIS() {
    updateTime();
    setInterval(updateTime, 1000);
    getSystemInfo();
    
    // Set focus to input
    commandInput.focus();
}

// Update current time and date
function updateTime() {
    const now = new Date();
    currentTime.textContent = now.toLocaleTimeString();
    currentDate.textContent = now.toLocaleDateString('en-US', {
        weekday: 'long',
        year: 'numeric',
        month: 'long',
        day: 'numeric'
    });
}

// Get system information
async function getSystemInfo() {
    try {
        const response = await fetch(`${API_URL}/api/info`);
        if (response.ok) {
            const data = await response.json();
            systemStatus.textContent = 'All Systems Operational';
            systemStatus.style.color = '#00d4ff';
        }
    } catch (error) {
        console.error('Error fetching system info:', error);
        systemStatus.textContent = 'Connection Error';
        systemStatus.style.color = '#ff6b6b';
    }
}

// Send command to JARVIS
async function sendCommand(commandText) {
    const text = commandText || commandInput.value.trim();
    
    if (!text) return;
    
    // Clear input
    commandInput.value = '';
    
    // Add user message to chat
    addMessage('You', text, 'user-message');
    
    try {
        const response = await fetch(`${API_URL}/api/command`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                command: text,
                speak: speechEnabled
            })
        });
        
        if (response.ok) {
            const data = await response.json();
            addMessage('JARVIS', data.response, 'system-message');
            
            // Speak response if enabled
            if (speechEnabled) {
                await speakText(data.response);
            }
        } else {
            const error = await response.json();
            addMessage('JARVIS', 'I encountered an error processing your request, sir.', 'system-message');
        }
    } catch (error) {
        console.error('Error:', error);
        addMessage('JARVIS', 'Connection error. Is the backend server running?', 'system-message');
    }
}

// Add message to chat display
function addMessage(sender, text, className) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${className}`;
    
    const timestamp = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
    
    messageDiv.innerHTML = `
        <span class="sender">${sender}</span>
        <span class="text">${escapeHtml(text)}</span>
        <span class="time">${timestamp}</span>
    `;
    
    chatDisplay.appendChild(messageDiv);
    
    // Auto-scroll to bottom
    chatDisplay.scrollTop = chatDisplay.scrollHeight;
}

// Toggle microphone (voice input)
async function toggleMicrophone() {
    if (isListening) return;
    
    if (continuousListening) {
        // Stop continuous listening
        continuousListening = false;
        wakeWordDetected = false;
        micBtn.classList.remove('active');
        micBtn.innerHTML = '<span>🎤 Listen</span>';
        micBtn.style.background = '';
        addMessage('Aria', 'Continuous listening disabled.', 'system-message');
        return;
    }
    
    // Start continuous listening mode
    continuousListening = true;
    micBtn.classList.add('active');
    micBtn.innerHTML = '<span>🎤 Always Listening</span>';
    addMessage('Aria', 'Continuous listening enabled. Say "Hey Aria" or "Aria" to wake me up!', 'system-message');
    
    // Start continuous listening loop
    startContinuousListening();
}

// Continuous listening with wake word detection
async function startContinuousListening() {
    // Update button to show listening state
    micBtn.innerHTML = '<span>👂 Listening...</span>';
    
    while (continuousListening) {
        try {
            isListening = true;
            
            const response = await fetch(`${API_URL}/api/listen`, {
                method: 'POST'
            });
            
            if (response.ok) {
                const data = await response.json();
                
                // Check if speech recognition is disabled
                if (data.error && data.error.includes('Speech recognition is not available')) {
                    addMessage('Aria', 'Voice features are currently disabled. Please install PyAudio to enable voice commands.', 'system-message');
                    continuousListening = false;
                    micBtn.classList.remove('active');
                    micBtn.innerHTML = '<span>🎤 Voice Disabled</span>';
                    return;
                }
                
                // Skip if timeout (normal in continuous listening)
                if (data.timeout) {
                    continue;
                }
                
                const heardText = data.heard.toLowerCase();
                
                // Check for wake words
                if (heardText.includes('hey aria') || heardText.includes('aria') || 
                    heardText.includes('hey arias') || heardText.includes('arias')) {
                    
                    wakeWordDetected = true;
                    // Flash the button to indicate wake word detected
                    micBtn.innerHTML = '<span>🎯 Wake Word!</span>';
                    micBtn.style.background = '#4CAF50';
                    setTimeout(() => {
                        micBtn.innerHTML = '<span>🎤 Listening...</span>';
                        micBtn.style.background = '';
                    }, 1000);
                    
                    addMessage('You', data.heard, 'user-message');
                    addMessage('Aria', 'Yes? I\'m listening...', 'system-message');
                    
                    // Wait for the actual command
                    await listenForCommand();
                } else if (wakeWordDetected) {
                    // If wake word was detected previously, treat this as a command
                    addMessage('You', data.heard, 'user-message');
                    addMessage('Aria', data.response, 'system-message');
                    
                    if (speechEnabled) {
                        await speakText(data.response);
                    }
                    
                    wakeWordDetected = false;
                }
                // If no wake word and not in command mode, ignore the audio
            } else {
                // Only show error if not in continuous mode
                if (!continuousListening) {
                    const error = await response.json();
                    addMessage('Aria', `Microphone error: ${error.error}`, 'system-message');
                }
            }
        } catch (error) {
            if (!continuousListening) {
                console.error('Microphone error:', error);
                addMessage('Aria', 'Microphone feature requires backend server running and audio permissions.', 'system-message');
            }
        } finally {
            isListening = false;
            
            // Small delay to prevent overwhelming the server
            if (continuousListening) {
                await new Promise(resolve => setTimeout(resolve, 500));
            }
        }
    }
    
    // Reset button when continuous listening stops
    micBtn.innerHTML = '<span>🎤 Listen</span>';
}

// Listen for command after wake word
async function listenForCommand() {
    try {
        isListening = true;
        
        const response = await fetch(`${API_URL}/api/listen`, {
            method: 'POST'
        });
        
        if (response.ok) {
            const data = await response.json();
            addMessage('You', data.heard, 'user-message');
            addMessage('Aria', data.response, 'system-message');
            
            if (speechEnabled) {
                await speakText(data.response);
            }
        }
    } catch (error) {
        console.error('Command listening error:', error);
    } finally {
        isListening = false;
        wakeWordDetected = false;
    }
}

// Toggle speech output
function toggleSpeech() {
    speechEnabled = !speechEnabled;
    speakBtn.classList.toggle('active');
    
    if (speechEnabled) {
        addMessage('Aria', 'Speech output enabled.', 'system-message');
    } else {
        addMessage('Aria', 'Speech output disabled.', 'system-message');
    }
}

// Text-to-speech function
async function speakText(text) {
    try {
        const response = await fetch(`${API_URL}/api/speak`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ text: text })
        });
        
        if (!response.ok) {
            console.error('Speech synthesis failed');
        }
    } catch (error) {
        console.error('Speech error:', error);
    }
}

// Clear chat history
function clearChat() {
    chatDisplay.innerHTML = `
        <div class="message system-message">
            <span class="sender">Aria</span>
            <span class="text">Chat history cleared. How can I help you?</span>
            <span class="time">Just now</span>
        </div>
    `;
    commandInput.focus();
}

// Escape HTML for security
function escapeHtml(text) {
    const map = {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#039;'
    };
    return text.replace(/[&<>"']/g, m => map[m]);
}

// Allow speech synthesis using Web Speech API as fallback
function enableBrowserSpeech(text) {
    if ('speechSynthesis' in window) {
        const utterance = new SpeechSynthesisUtterance(text);
        utterance.rate = 1.0;
        utterance.pitch = 1.0;
        window.speechSynthesis.speak(utterance);
    }
}
