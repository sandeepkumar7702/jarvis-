J.A.R.V.I.S. WINDOWS DESKTOP ASSISTANT

INSTALL
1. Extract this ZIP.
2. Open BUDDY_JARVIS_Windows folder.
3. Double-click install.bat and wait.
4. Double-click start.bat.

VS CODE
Open the folder in VS Code. Open Terminal > New Terminal.
Run: py -m pip install -r requirements.txt
Then: py main.py

EXAMPLE COMMANDS
open chrome
open vs code
open calculator
open paint
open file explorer
open youtube
open whatsapp
search for python tutorials
close notepad
what time is it
date
help

FEATURES
- Windows desktop dashboard
- Text and microphone commands
- Speech responses (if installed)
- Launch common Windows apps
- Find other apps using Start Menu shortcuts
- Close listed apps only after confirmation
- Open websites and Google searches

NOTES
- Designed for Windows 10/11; Python 3.11 or 3.12 recommended.
- Voice recognition needs a microphone and internet. Audio is sent to Google's
  online speech-recognition service when you use the microphone.
- Closing apps can lose unsaved work. Save first and review the confirmation.
- Some apps may refuse to close or use different executable names.
- Add more app names in the ALIASES dictionary near the top of main.py.
- This is not an unrestricted AI agent and does not run arbitrary terminal commands.
- Press LISTEN when you want voice recognition; it is not always listening for a wake word.
- If PyAudio installation fails, typed commands remain available.
