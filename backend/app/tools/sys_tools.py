import os
import subprocess

def open_application(app_name: str) -> str:
    """Launches an application installed on the Windows system."""
    try:
        # 'start' is the standard Windows command to open applications or URLs
        os.system(f"start {app_name}")
        return f"Successfully opened {app_name}."
    except Exception as e:
        return f"Failed to launch {app_name}: {str(e)}"

def create_directory(path: str) -> str:
    """Creates a local folder on Windows."""
    try:
        os.makedirs(path, exist_ok=True)
        return f"Directory created at '{path}'."
    except Exception as e:
        return f"Error creating directory: {str(e)}"

# Registry map for Jarvis's LLM brain
AVAILABLE_TOOLS = {
    "open_application": open_application,
    "create_directory": create_directory
}