import speech_recognition as sr
import pyttsx3
import datetime
import wikipediaapi
import webbrowser
import pywhatkit
import os
import subprocess
import sys
import time
#--text to speech --
engine=pyttsx3.init()
engine.setProperty("rate",150) #adjusting speaking speed 

def speak(text):
    engine.say(text)
    # correct method name: runAndWait (camelCase W)
    engine.runAndWait()

#--Greeting--
def wishMe():
    hour=int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak("Good Morning!")
    elif hour>=12 and hour<18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")
    speak("I am your assistant. How can I help you?")
#--listen to command--
def takeCommand():
    """Listen from microphone and return lowercased string. Returns empty string on failure."""
    r = sr.Recognizer()
    timeout = 10
    phrase_time_limit = 15
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 0.7
        try:
            audio = r.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
        except sr.WaitTimeoutError:
            print("No speech detected (timeout).")
            return ""
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-IN')  # change as needed
        print(f"You said: {query}")
        return query.lower()
    except sr.UnknownValueError:
        speak("Sorry, I didn't understand that.")
        return ""
    except sr.RequestError:
        speak("Network error. Please check your internet connection.")
        return ""
#--wikipedia search--
# Initialize wikipediaapi with a proper user agent
# See: https://meta.wikimedia.org/wiki/User-Agent_policy
try:
    wiki_wiki = wikipediaapi.Wikipedia(user_agent="chatbot/assistant 1.0 (https://example.com)", language='en')
except AssertionError as e:
    # If the library refuses to initialize without a valid user agent, log and set to None
    print(str(e))
    wiki_wiki = None

def wiki_search(query):
    if wiki_wiki is None:
        speak("Wikipedia is currently unavailable. I can't perform that search.")
        return
    page = wiki_wiki.page(query)
    if page.exists():
        summary=page.summary[:800]  #shorten if long
        speak("According to Wikipedia")
        speak(summary)
    else:
        speak("I couldn't find that on wikipedia")
#--Main loop--
def main():
    wishMe()
    while True:
        query = takeCommand()
        if not query:
            # nothing recognized,contiue listening
            continue
        #exit
        if 'exit' in query or 'quit' in query or 'stop' in query:
            speak("Goodbye.Have a Good Day!")
            break
        #time
        elif "time" in query:
            strTime=datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The time is {strTime}")
        #wikipedia
        elif 'wikipedia' in query:
            topic=query.replace("wikipedia","").strip()
            if topic:
                wiki_search(topic)
            else:
                speak("What should I search on Wikipedia?")
        #open website
        elif "open google" in query:
            webbrowser.open("google.com")
            speak("Opening Google")
        elif query.startswith("search") or query.startswith("google"):
            #search the rest on web 
            term=query.replace("search","").replace("google","").strip()
            if term:
                pywhatkit.search(term)
                speak(f"Searching for {term} on Google")
            else:
                speak("What should I search for?")
        #play  on youtube
        elif ("play" in query and "youtube" in query) or query.startswith("play"):
            #eg play shape of you
            song=query.replace("play","").replace("on youtube","").strip()
            if song:
                speak(f"Playing {song} on YouTube")
                pywhatkit.playonyt(song)
            else:
                speak("What should I play on YouTube?")
        #system commands
        elif "open notepad" in query:
            # use correct spelling: startswith
            if sys.platform.startswith("win"):
                subprocess.Popen(["notepad.exe"])
                speak("Opening Notepad")
            else:
                speak("Notepad is not available on this operating system.")
        else:
            speak("I am not sure how to do that yet.I can search web or wikipedia for you")
            pywhatkit.search(query)
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("stopped by user")
    finally:
        # ensure pyttsx3 TTS engine stops cleanly
        try:
            engine.stop()
        except Exception:
            pass
        