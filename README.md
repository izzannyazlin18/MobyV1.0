# Moby: Modular AI Assistant

Moby is a modular, voice-integrated AI assistant built to process audio inputs locally and leverage advanced cloud-based language models for responsive, natural audio communication.

## 🚀 Features
* **Voice-to-Voice Loop:** Integrates real-time audio recording, digital gain boosting, and local text-to-speech feedback.
* **Intelligent Responses:** Backed by the Gemini API to deliver concise, context-aware, and supportive answers.
* **RAM-Optimized Audio:** Utilizes dynamic local file handling and audio streaming to maintain a light performance footprint.

## 🛠️ Hardware & Architecture
* **Core Processor:** Raspberry Pi Zero 2W (or compatible system)
* **Audio Input:** INMP441 I2S Microphone Array (configured for Mono 48kHz audio sampling)
* **Audio Output:** Configured audio driver channel handling local playback via Pygame
* **Primary Libraries:** `google-genai`, `sounddevice`, `gTTS`, `pygame`, `scipy`

## 📂 Repository Structure
* `main.py` - Core execution script containing the audio capturing, API processing pipeline, and response loops.
* `README.md` - Documentation and system architecture overview.

## ⚡ Quick Start

1. **Clone the Repository:**
   ```bash
   git clone [https://github.com/izzannyazlin18/MobyV1.0.git](https://github.com/izzannyazlin18/MobyV1.0.git)
   cd MobyV1.0
   
2. **Install Dependencies:**
```bash
pip install google-genai sounddevice gTTS pygame scipy python-dotenv
```
3. **Configure Environment Variables:**
Create a .env file in the root directory and add your API credentials:
```plaintext
GEMINI_API_KEY=your_actual_api_key_here
```
4. **Run the Assistant:**
```bash
python MOBYV1.0.py
```
   
