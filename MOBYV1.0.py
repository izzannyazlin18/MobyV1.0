import numpy as np
import time
import sounddevice as sd
from scipy.io.wavfile import write
from google import genai
from google.genai import types
from gtts import gTTS
import io
import os
import pygame


#AI Configuration
API_KEY = 'api-key-here' #replace with your Gemini API key
MODEL_ID = 'gemini-2.5-flash'

#Mic Configuration
FS = 48000 #audio sampling rate
SECONDS = 8#listening period
FILENAME = 'input_audio.wav'
GAIN = 20.0#digital boost for audio input

#Initialize Gemini Client
client = genai.Client(api_key=API_KEY)

def speak(text):
    #Synthesize
    tts = gTTS(text=text, lang='en')
    
    #Store in RAM
    audio_fp = io.BytesIO()
    tts.write_to_fp(audio_fp)
    audio_fp.seek(0) #rewind 'virtual tape' to the start

    #Initialize driver
    pygame.mixer.init(frequency=44100)
    pygame.mixer.music.load(audio_fp)
    
    print(text)
    
    #Play & wait
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        time.sleep(0.1)
        
    pygame.mixer.quit() #cleanup so bluetooth channel is free

def record_and_ask():

    #Record audio input (Mic in Mono)
    print("Listening...")
    recording = sd.rec(int(SECONDS * FS), samplerate = FS, channels = 1, dtype ='float32')
    sd.wait()
    
    #Apply gain to input & save input file
    write(FILENAME, FS, recording * GAIN)



def ask_gemini():
    #Open recorded input file
    with open(FILENAME, "rb") as f:
        audio_bytes = f.read()
        
    #send audio files to gemini with specific instructions
    response = client.models.generate_content(
        model=MODEL_ID,
        contents=[
            types.Part.from_text(text=(
                "You are a helpful companion. Listen to the audio,"
                "and give a concise yet helpful, and supportive spoken answer to the question asked."
                "Limit you response to only four sentences."
                "Do not just transcribe the audio; provide actual answer."
                )),
            types.Part.from_bytes(data=audio_bytes, mime_type="audio/wav")
            ]
        )

    #Getting answer from Gemini
    answer = response.text
    return answer

if __name__ == "__main__":
    print("MOBY V 1.0: Modular AI Assistant")

    try:
        speak("Hey! How can I help you today?")
        time.sleep(0.5)

        record_and_ask()

        speak("Gotcha! Let me think...")

        answer = ask_gemini()
        if answer:
            speak(answer)

    except Exception as e:
        print(f" An error occured: {e}")
        speak("I'm sorry, I ran into a bit of trouble. Can you try again.")


    finally:
        if os.path.exists(FILENAME):
            os.remove(FILENAME)

