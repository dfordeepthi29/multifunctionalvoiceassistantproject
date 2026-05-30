import pyttsx3
import speech_recognition as sr
import webbrowser
import datetime
import pywhatkit
import pyautogui
import psutil
import time
import os
import wikipedia
import pyjokes
from modules.weather import get_weather

# ---------------- TEXT TO SPEECH ---------------- #

engine = pyttsx3.init()

engine.setProperty('rate', 170)
engine.setProperty('volume', 1)

# ---------------- SPEECH RECOGNITION ---------------- #

listener = sr.Recognizer()

listener.energy_threshold = 300
listener.pause_threshold = 0.8

# ---------------- SPEAK FUNCTION ---------------- #

def speak(text):

    print("Assistant:", text)

    engine.say(text)

    engine.runAndWait()

# ---------------- TAKE COMMAND ---------------- #

def take_command():

    command = ""

    try:

        with sr.Microphone() as source:

            print("\nListening...")

            listener.adjust_for_ambient_noise(source, duration=1)

            voice = listener.listen(
                source,
                timeout=5,
                phrase_time_limit=5
            )

            command = listener.recognize_google(voice)

            command = command.lower()

            print("You said:", command)

    except Exception as e:

        print("Error:", e)

    return command

# ---------------- MAIN FUNCTION ---------------- #

def run_assistant():

    command = take_command()

    # STOP
    if 'stop' in command or 'close' in command:

        speak("Stopping assistant")

        raise SystemExit
        # GREETING
    elif 'hello' in command or 'hi' in command:

        speak("Hello Deepthi, how can I help you")

    # YOUR NAME
    elif 'your name' in command:

        speak("I am your voice assistant")

    # WHO CREATED YOU
    elif 'who created you' in command:

        speak("Deepthi created me")

    # THANK YOU
    elif 'thank you'  in command or 'thank' in command:

        speak("Welcome Deepthi")

    # GOOD MORNING
    elif 'good morning' in command:

        speak("Good morning Deepthi")

    # GOOD NIGHT
    elif 'good night' in command:

        speak("Good night Deepthi")


    # OPEN NOTEPAD
    elif 'open notepad' in command:

        speak("Opening notepad")

        os.system("notepad")

        # OPEN CALCULATOR
    elif 'open calculator' in command:

        speak("Opening calculator")

        os.system("calc")

    # RESTART
    elif 'restart computer' in command:

        speak("Restarting computer")

        os.system("shutdown /r /t 5")

    # BATTERY
    elif 'battery' in command:

        battery = psutil.sensors_battery()

        percent = battery.percent

        speak(f"Battery is at {percent} percent")
# I AM SAD
    elif 'i am sad' in command:

        speak("Everything will be okay Deepthi")

    # OPEN CAMERA
    elif 'open camera' in command:

        speak("Opening camera")

        os.system("start microsoft.windows.camera:")

        # JOKE
    elif 'tell me a joke' in command:

        joke = pyjokes.get_joke()

        speak(joke)

    # SCREENSHOT
    elif 'screenshot' in command:

        name = f"screenshot_{time.time()}.png"

        screenshot = pyautogui.screenshot()

        screenshot.save(name)

        speak("Screenshot taken")


    # OPEN YOUTUBE
    elif 'open youtube' in command:

        speak("Opening YouTube")

        webbrowser.open("https://www.youtube.com")

    # OPEN GOOGLE
    elif 'open google' in command:

        speak("Opening Google")

        webbrowser.open("https://www.google.com")

    # OPEN CHAT GPT
    elif 'open chatgpt' in command:

        speak("Opening Chat GPT")

        webbrowser.open("https://chat.openai.com")

    # TIME
    elif 'time' in command:

        current_time = datetime.datetime.now().strftime('%I:%M %p')

        speak("Current time is " + current_time)

    # DATE
    elif 'date' in command:

        current_date = datetime.datetime.now().strftime('%d %B %Y')

        speak("Today's date is " + current_date)

    # PLAY SONG
    elif 'play' in command:

        song = command.replace('play', '')

        speak("Playing " + song)

        pywhatkit.playonyt(song)

    # PAUSE
    elif 'pause' in command:

        speak("Pausing")

        pyautogui.press('space')

    # RESUME
    elif 'resume' in command:

        speak("Resuming")

        pyautogui.press('space')

    # MUTE
    elif 'mute' in command:

        speak("Muting")

        pyautogui.press('m')

    # VOLUME UP
    elif 'volume up' in command:

        speak("Increasing volume")

        pyautogui.press('up')

    # VOLUME DOWN
    elif 'volume down' in command:

        speak("Decreasing volume")

        pyautogui.press('down')

    # FULL SCREEN
    elif 'full screen' in command:

        speak("Opening full screen")

        pyautogui.press('f')

    # WIKIPEDIA
    elif 'who is' in command:

        person = command.replace('who is', '')

        info = wikipedia.summary(person, 2)

        speak(info)

        print(info)

    # MOTIVATION
    elif 'motivate me' in command:

        speak("Believe in yourself Deepthi. You can do great things")
    
    # OPEN VS CODE
    elif 'open vs code' in command:

       speak("Opening Visual Studio Code")

       os.system("code")


# OPEN INSTAGRAM
    elif 'open instagram' in command:

         speak("Opening Instagram")

         webbrowser.open("https://www.instagram.com")


# SING SONG
    elif 'sing a song' in command:

        speak("La la la la")


    # CLOSE TAB
    elif 'close tab' in command:

        speak("Closing tab")

        pyautogui.hotkey('ctrl', 'w')

  
    # WEATHER
    elif 'weather' in command:
        city = command.replace('weather', '').strip()
        print("City =", city)
        weather_report = get_weather(city)
        print(weather_report)
        speak(weather_report)

            
    # SEARCH GOOGLE
    elif 'search' in command:

        search_query = command.replace('search', '')

        speak("Searching " + search_query)

        webbrowser.open(
            "https://www.google.com/search?q=" + search_query
        )

    # UNKNOWN COMMAND
    else:

        print("Command not recognized")

# ---------------- CONTINUOUS RUN ---------------- #

speak("Voice assistant started")

try:

    while True:

        run_assistant()

except KeyboardInterrupt:

    print("\nAssistant stopped manually")