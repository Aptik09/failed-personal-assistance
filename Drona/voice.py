"""Voice Module - Text-to-Speech and Speech-to-Text for Drona

Features:
- Offline TTS (text-to-speech) using pyttsx3
- STT (speech-to-text) using SpeechRecognition
- Voice output for all Drona responses
- Voice input alternative to typing

Usage:
  from voice import speak, listen
  
  speak("Hello world")  # Drona speaks
  text = listen()       # Listen for user input
"""
import pyttsx3
import os
import sys

try:
    import speech_recognition as sr
    _HAS_STT = True
except Exception:
    _HAS_STT = False

# Initialize TTS engine
engine = pyttsx3.init()
engine.setProperty('rate', 150)  # Speed (words per minute)
engine.setProperty('volume', 0.9)  # Volume (0.0 to 1.0)


def speak(text: str, wait=True) -> None:
    """Speak text using offline TTS.
    
    Args:
        text: Text to speak
        wait: If True, wait for speech to finish before returning
    """
    if not text or not text.strip():
        return
    
    # Clean text (remove markdown, extra spaces)
    text = text.replace('**', '').replace('*', '').replace('_', '')
    text = ' '.join(text.split())[:1000]  # Limit to 1000 chars
    
    try:
        engine.say(text)
        if wait:
            engine.runAndWait()
        else:
            engine.startLoop(False)
            engine.iterate()
            engine.endLoop()
    except Exception as e:
        print(f"TTS Error: {e}")


def stop_speaking() -> None:
    """Stop current speech."""
    try:
        engine.stop()
    except Exception:
        pass


def set_voice_speed(wpm: int = 150) -> None:
    """Set speech speed in words per minute (typical: 100-200)."""
    engine.setProperty('rate', max(50, min(300, wpm)))


def set_voice_volume(vol: float = 0.9) -> None:
    """Set volume (0.0 to 1.0)."""
    engine.setProperty('volume', max(0.0, min(1.0, vol)))


def listen(timeout: int = 10, language: str = 'en-US') -> str:
    """Listen for speech input using microphone.
    
    Args:
        timeout: Seconds to wait for speech
        language: Language code (e.g., 'en-US', 'es-ES')
    
    Returns:
        Recognized text or empty string if not recognized
    """
    if not _HAS_STT:
        return ""
    
    try:
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            print("🎤 Listening...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = recognizer.listen(source, timeout=timeout)
        
        try:
            text = recognizer.recognize_google(audio, language=language)
            print(f"✓ Heard: {text}")
            return text
        except sr.UnknownValueError:
            print("❌ Could not understand audio")
            return ""
        except sr.RequestError as e:
            print(f"❌ STT Error: {e}")
            return ""
    except Exception as e:
        print(f"❌ Microphone Error: {e}")
        return ""


def get_available_voices() -> list:
    """Get list of available TTS voices."""
    try:
        voices = engine.getProperty('voices')
        return [{'id': v.id, 'name': v.name, 'languages': v.languages} for v in voices]
    except Exception:
        return []


def set_voice_id(voice_id: int = 0) -> None:
    """Set which voice to use (0=default, 1=alternative, etc.)."""
    try:
        voices = engine.getProperty('voices')
        if 0 <= voice_id < len(voices):
            engine.setProperty('voice', voices[voice_id].id)
    except Exception:
        pass


# Demo/test
if __name__ == '__main__':
    print("🎤 Drona Voice Module Test\n")
    
    # Test TTS
    speak("Hello! I am Drona, your personal AI assistant.")
    speak("I can speak to you and listen to your commands.")
    
    # Test voice settings
    print("\nTesting voice speed...")
    set_voice_speed(100)
    speak("This is slow speech")
    
    set_voice_speed(200)
    speak("This is fast speech")
    
    # Reset
    set_voice_speed(150)
    
    print("\n✅ Voice module working!")
