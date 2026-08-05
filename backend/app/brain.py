import os
from PIL import Image
from dotenv import load_dotenv
from google import genai
from google.genai import types

from app.memory import JarvisMemory

# System tools
from app.tools.sys_tools import (
    AVAILABLE_TOOLS as SYS_TOOLS,
    open_application,
    create_directory,
)

# Vision tools
from app.tools.vision_tools import (
    capture_screen,
    capture_webcam,
)

load_dotenv()

# Merge all tools
ALL_TOOLS = {
    **SYS_TOOLS,
    "capture_screen": capture_screen,
    "capture_webcam": capture_webcam,
}


class JarvisBrain:
    def __init__(self):
        self.client = genai.Client(
            api_key=os.environ.get("GEMINI_API_KEY")
        )
        self.memory = JarvisMemory()

    def process_input(self, user_text: str) -> str:
        self.memory.log_message("user", user_text)

        system_prompt = (
            "You are JARVIS, an AI Operating System assistant. "
            "You HAVE full vision and OS automation capabilities through your tools. "
            "When the user asks to see, look, describe the screen, or look through the camera, "
            "you MUST call the `capture_screen` or `capture_webcam` tool immediately. "
            "NEVER tell the user you cannot see or analyze images."
        )

        response = self.client.models.generate_content(
            model="gemini-2.5-flash",
            contents=user_text,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                tools=[
                    open_application,
                    create_directory,
                    capture_screen,
                    capture_webcam,
                ],
            ),
        )

        # Handle tool calls
        if response.function_calls:
            for call in response.function_calls:

                func_name = call.name
                func_args = call.args or {}

                if func_name not in ALL_TOOLS:
                    continue

                # Execute tool
                result = ALL_TOOLS[func_name](**func_args)

                self.memory.log_message(
                    "system",
                    f"Tool {func_name} executed: {result}",
                )

                # Vision tools handling
                if func_name in ["capture_screen", "capture_webcam"]:

                    if not os.path.exists(result):
                        return f"Tool failed to capture image: {result}"

                    try:
                        image = Image.open(result)

                        vision_response = self.client.models.generate_content(
                            model="gemini-2.5-flash",
                            contents=[
                                image,
                                f"The user asked: {user_text}\n\nAnalyze this image in detail and answer the user.",
                            ],
                        )

                        reply = vision_response.text

                    finally:
                        image.close()
                        if os.path.exists(result):
                            os.remove(result)

                    self.memory.log_message("assistant", reply)
                    return reply

                # Normal tools
                return f"Executed {func_name}: {result}"

        # If model failed to trigger tool automatically, fall back
        reply = response.text
        self.memory.log_message("assistant", reply)
        return reply