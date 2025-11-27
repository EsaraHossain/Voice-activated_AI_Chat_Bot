# ChatBot Assistant

A simple voice-enabled assistant built in Python that listens to voice commands and performs actions such as searching Wikipedia, opening websites, playing YouTube videos, and running basic system commands like opening Notepad.

This project is a small personal assistant that demonstrates integration with speech-to-text, text-to-speech, and web automation libraries.

## Features
- Speech recognition (microphone input) using `SpeechRecognition`
- Text-to-speech using `pyttsx3`
- Wikipedia search using `wikipedia-api` (with user-agent awareness)
- Web search and YouTube playback using `pywhatkit`
- Open websites via `webbrowser`
- Run simple system commands (Windows Notepad example)

---

## Quick Start (Windows)

Prerequisites
- Python 3.10+ (or a supported version installed)
- Git (optional)
- A Windows system with microphone and speakers for voice features
- A virtual environment is recommended

1. Open PowerShell and create a (virtual environment) if you haven't already:

```powershell
cd C:\Users\ESARA\Downloads\chatbot
python -m venv myenv
\myenv\Scripts\Activate.ps1
```

2. Install dependencies

```powershell
pip install -r requirements.txt
# If you get PyAudio installation errors on Windows, try installing with pipwin:
# pip install pipwin; pipwin install pyaudio
```

3. Run the assistant

```powershell
python assistant.py
```

4. Sample voice commands
- "Time" - tells the current time
- "Wikipedia Python" - searches Wikipedia
- "Search for pandas read csv" - opens a browser search
- "Play despacito on youtube" - plays on YouTube
- "Open notepad" - opens Windows Notepad
- "Exit" / "Stop" / "Quit" - stops the assistant

---

## Notes and Troubleshooting
- If you encounter the error message regarding the Wikipedia user agent, the code has been updated to use a proper user agent string by default (example shown). If you want to change it, update the user_agent variable in `assistant.py`.
- The assistant will speak status messages using `pyttsx3`. If you see driver cleanup or `ctypes` callback errors on exit, ensure the script is stopped cleanly (it now attempts to call `engine.stop()` in a `finally` block).
- If `PyAudio` fails to install, use `pipwin install pyaudio` (Windows) or download a wheel matching your Python version and architecture.
- If you don't want to run the audio features for testing, you can mock `takeCommand()` or temporarily change it to read from input.

---

## Customization
- Change the `wikipediaapi` user-agent to a string that includes your app name and contact as requested in Wikimedia policy.
- Add more commands in the main loop to expand the assistant's capabilities.

---

## Contributing
- Pull requests welcome for new features and bug fixes. Please follow standard Python formatting and include tests or instructions when adding functionality.

---

## License
- This sample doesn't include a specific license. You may add a `LICENSE` file if you intend to publish or share the code.

---

## Acknowledgements
- Uses `SpeechRecognition`, `pyttsx3`, `wikipedia-api`, and `pywhatkit` for core features.
  
---

## Publishing to GitHub

1. Install Git for Windows: https://git-scm.com/download/win
2. (Optional) Install the GitHub CLI: https://cli.github.com
3. From PowerShell in the project root, run the helper script to initialize and push:

```powershell
# If you have Git and have created a remote repo at GitHub.com:
.\publish.ps1 -RepoName "chatbot" -RemoteUrl "https://github.com/<user>/<repo>.git"

# If you want the script to automatically create a public repo on GitHub (requires gh):
.\publish.ps1 -RepoName "chatbot" -CreateRemote
```

4. If you prefer to do it manually:

```powershell
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/<user>/<repo>.git
git push -u origin main
```
