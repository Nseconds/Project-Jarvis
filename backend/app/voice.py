import os
import asyncio
import tempfile
import speech_recognition as sr
import edge_tts
import pygame

class JarvisVoice:
    def __init__(self, voice_name: str = "en-US-ChristopherNeural"):
        self.voice_name = voice_name
        self.recognizer = sr.Recognizer()
        pygame.mixer.init()

    async def speak(self, text: str):
        """Synthesizes text into high-quality neural voice and plays it back."""
        if not text.strip():
            return

        communicate = edge_tts.Communicate(text, self.voice_name)
        
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as fp:
            temp_file = fp.name

        try:
            await communicate.save(temp_file)
            
            # Play generated audio
            pygame.mixer.music.load(temp_file)
            pygame.mixer.music.play()
            
            while pygame.mixer.music.get_busy():
                await asyncio.sleep(0.1)
                
            pygame.mixer.music.unload()
        finally:
            if os.path.exists(temp_file):
                os.remove(temp_file)

    def listen(self, timeout: int = 5, phrase_limit: int = 10) -> str:
        """Captures microphone input and converts speech to text."""
        with sr.Microphone() as source:
            print("\n[JARVIS] Listening...")
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            try:
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_limit)
                print("[JARVIS] Processing speech...")
                text = self.recognizer.recognize_google(audio)
                print(f"[USER] {text}")
                return text
            except sr.WaitTimeoutError:
                return ""
            except sr.UnknownValueError:
                print("[JARVIS] Could not understand audio.")
                return ""
            except Exception as e:
                print(f"[JARVIS] Mic Error: {e}")
                return ""