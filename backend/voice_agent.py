import asyncio
import requests
from app.voice import JarvisVoice

API_URL = "http://127.0.0.1:8000/api/chat"
WAKE_WORD = "jarvis"

async def run_voice_loop():
    voice = JarvisVoice()
    await voice.speak("Voice systems online. Ready for command.")

    while True:
        try:
            user_speech = voice.listen(timeout=8, phrase_limit=12)
            
            if not user_speech:
                await asyncio.sleep(0.5)
                continue
                
            # Direct wake-word or execution filter
            if WAKE_WORD in user_speech.lower():
                command = user_speech.lower().replace(WAKE_WORD, "").strip()
                if not command:
                    await voice.speak("Yes?")
                    continue
            else:
                command = user_speech

            print(f"[SENDING TO BRAIN]: {command}")

            # Request resolution from FastAPI engine
            response = requests.post(
                API_URL, 
                json={"message": command},
                headers={"Content-Type": "application/json"}
            )

            if response.status_code == 200:
                reply = response.json().get("reply", "No response.")
                print(f"[JARVIS REPLY]: {reply}")
                await voice.speak(reply)
            else:
                await voice.speak("Error communicating with core backend.")

        except KeyboardInterrupt:
            print("\nShutting down Voice Agent.")
            break
        except Exception as e:
            print(f"Error in main loop: {e}")
            await asyncio.sleep(1)

if __name__ == "__main__":
    asyncio.run(run_voice_loop())