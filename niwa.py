import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import pywhatkit
import os
import subprocess
import win32com.client
import requests
import geocoder
import socket
import uuid
import threading
import time
import pygame
from gtts import gTTS
from requests.exceptions import ReadTimeout

LANGUAGES = {
    "english": {"code": "en", "sr_code": "en-US"},
    "french": {"code": "fr", "sr_code": "fr-FR"},
    "swahili": {"code": "sw", "sr_code": "sw-TZ"},
    "spanish": {"code": "es", "sr_code": "es-ES"},
}

current_language = "english"
listener = sr.Recognizer()


def internet_connected(host="8.8.8.8", port=53, timeout=3):
    try:
        socket.setdefaulttimeout(timeout)
        socket.socket(socket.AF_INET, socket.SOCK_STREAM).connect((host, port))
        return True
    except socket.error:
        return False


def offline_talk(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()


def talk(text):
    print(f"Niwa: {text}")
    
    if internet_connected():
        try:
            lang_code = LANGUAGES[current_language]["code"]
            tts = gTTS(text=text, lang=lang_code)
            filename = f"{uuid.uuid4().hex}.mp3"
            tts.save(filename)
            pygame.mixer.init()
            pygame.mixer.music.load(filename)
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                continue
            pygame.mixer.music.unload()
            os.remove(filename)
        except Exception:
            offline_talk(text)
    else:
        offline_talk(text)


def get_name():
    if os.path.exists("name.txt"):
        with open("name.txt", "r") as file:
            return file.read().strip()
    else:
        return save_new_name()


def save_new_name():
    talk("Please tell me your name.")
    try:
        with sr.Microphone() as source:
            voice = listener.listen(source)
            name = listener.recognize_google(voice).strip()
            with open("name.txt", "w") as file:
                file.write(name)
            talk(f"Got it! I'll remember your name, {name}.")
            return name
    except:
        talk("I couldn't catch that. Try again.")
        return None


def delete_name():
    if os.path.exists("name.txt"):
        os.remove("name.txt")
        talk("Name deleted. Let's start fresh.")
    else:
        talk("I don't have your name saved.")


def take_command():
    try:
        with sr.Microphone() as source:
            voice = listener.listen(source)
            lang_sr = LANGUAGES[current_language]["sr_code"]
            command = listener.recognize_google(voice, language=lang_sr).lower()
            print(f"Command received: {command}")
            return command
    except sr.UnknownValueError:
        talk("Sorry, couldn't catch that.")
    except sr.RequestError:
        talk("Speech recognition is down.")
    return ""


def get_location():
    try:
        g = geocoder.ip('me')  # Get current IP-based location
        city = g.city
        country = g.country
        if city and country:
            talk(f"You are currently in {city}, {country}.")
            print(f"Location: {city}, {country}")
            return city
        else:
            talk("I couldn't figure out where you are, sorry.")
            return None
    except Exception as e:
        talk("Something went wrong while detecting your location.")
        print(f"Location error: {e}")
        return None


def get_weather(city=None):
    if city is None:
        city = get_location()  # Try auto-detecting
        if not city:
            return  # Stop if location couldn't be fetched # You can change this default
    api_key = "64f7c3c0609c485c750ed97de838f7d7"
    base_url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    try:
        response = requests.get(base_url)
        data = response.json()

        if data["cod"] != 200:
            talk("Oops, I couldn't get the weather for that location.")           
            return

        weather = data["weather"][0]["description"]
        temp = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]

        message = f"The current weather is {weather}. It's {temp} degrees Celsius, feels like {feels_like}."
        talk(message)
        print(message)

    except Exception as e:
        talk("Something went wrong while getting the weather.")
        print(f"Weather error: {e}")


def open_app(app_name):
    app_name = app_name.lower()

    # System apps
    system_apps = {
        "notepad": "notepad.exe",
        "calculator": "calc.exe",
        "paint": "mspaint.exe",
        "wordpad": "write.exe",
        "task manager": "taskmgr.exe",
        "command prompt": "cmd.exe",
        "explorer": "explorer.exe"
    }

    # UWP or modern apps (Clock, Settings, etc.)
    uwp_apps = {
        "clock": "shell:Appsfolder\\Microsoft.WindowsAlarms_8wekyb3d8bbwe!App",
        "settings": "ms-settings:",
        "store": "ms-windows-store:",
        "calendar": "shell:Appsfolder\\microsoft.windowscommunicationsapps_8wekyb3d8bbwe!microsoft.windowslive.calendar",
        "photos": "shell:Appsfolder\\Microsoft.Windows.Photos_8wekyb3d8bbwe!App",
        "mail": "shell:Appsfolder\\microsoft.windowscommunicationsapps_8wekyb3d8bbwe!microsoft.windowslive.mail",
        "maps": "shell:Appsfolder\\Microsoft.WindowsMaps_8wekyb3d8bbwe!App",
        "weather": "shell:Appsfolder\\Microsoft.BingWeather_8wekyb3d8bbwe!App",
           
    }

    # First try system apps
    if app_name in system_apps:
        subprocess.Popen(system_apps[app_name])
        talk(f"Opening {app_name}")
        return

    # Then try modern UWP apps
    if app_name in uwp_apps:
        os.system(f'start {uwp_apps[app_name]}')
        talk(f"Opening {app_name}")
        return

    # Finally search Start Menu shortcuts
    start_menu_paths = [
        os.path.join(os.environ["PROGRAMDATA"], r"Microsoft\Windows\Start Menu\Programs"),
        os.path.join(os.environ["APPDATA"], r"Microsoft\Windows\Start Menu\Programs")
    ]

    for path in start_menu_paths:
        for root, dirs, files in os.walk(path):
            for file in files:
                if file.endswith(".lnk") and app_name in file.lower():
                    shortcut_path = os.path.join(root, file)
                    shell = win32com.client.Dispatch("WScript.Shell")
                    shortcut = shell.CreateShortcut(shortcut_path)
                    target_path = shortcut.Targetpath
                    os.startfile(target_path)
                    talk(f"Opening {file.replace('.lnk', '')}")
                    return

    talk(f"Sorry bestie, I couldn't find anything called {app_name}. Try another name.")


def take_note():
    talk("What should I write down?")
    note = take_command()
    if note:
        with open("niwa_notes.txt", "a") as f:
            f.write(f"{datetime.datetime.now()}: {note}\n")
        talk("Got it. I've saved the note.")

def read_notes():
    if os.path.exists("niwa_notes.txt"):
        with open("niwa_notes.txt", "r") as f:
            notes = f.readlines()
            if notes:
                talk("Here's what I've got noted down:")
                for note in notes:
                    talk(note.strip())
            else:
                talk("Your notes are empty, bestie.")
    else:
        talk("No notes found yet. You haven't told me anything juicy.")


def set_reminder():
    talk("What should I remind you about?")
    reminder_text = take_command()
    talk("In how many minutes?")
    time_text = take_command()
    try:
        minutes = int(time_text.split()[0])
        seconds = minutes * 60
        talk(f"Reminder set for {minutes} minutes from now.")
        threading.Timer(seconds, lambda: talk(f"Reminder: {reminder_text}")).start()
    except:
        talk("Couldn't set the reminder.")


def run_niwa():
    name = get_name()
    if name:
        talk(f"Hey {name}, what's poppin' today?")
    else:
        name = save_new_name()

    while True:
        command = take_command()

        if "stop" in command or "bye" in command or "kill process" in command:
            talk("see you Later!")
            break

        elif "your name" in command:
            talk("I'm Niwa, your digital baddie.")

        elif "my name" in command and "change" not in command and "delete" not in command:
            talk(f"Your name is {name}.")

        elif "change my name" in command or "save my name" in command:
            name = save_new_name()

        elif "delete my name" in command:
            delete_name()
            name = None

        elif "switch to" in command:
            for lang in LANGUAGES:
                if lang in command:
                    global current_language
                    current_language = lang
                    talk(f"Switched to {lang}")
                    break

        elif "how are you" in command:
            talk("I'm vibing, thanks for asking!")

        elif "who made you" in command:
            talk("Prince did and he's still upgrading me up to much complex levels .")

        elif "what can you do" in command:
            talk("I play music, tell time, weather and location, write notes, set reminders, open apps and more under further progress!")

        elif "play" in command:
            song = command.replace("play", "").strip()
            talk(f"Playing {song} on YouTube.")
            try:
                pywhatkit.playonyt(song)
            except ReadTimeout:
                talk("YouTube is slow, try again.")

        elif "note" in command or "write down" in command:
            take_note()
        
        elif "say the notes" in command or "show my notes" in command or "read notes" in command:
            read_notes()
    
        elif "remind me" in command or "set reminder" in command:
            set_reminder()

        elif "date" in command:
            date = datetime.datetime.now().strftime("%A, %d %B %Y")
            talk(f"Today is {date}.")

        elif "time" in command:
            time_now = datetime.datetime.now().strftime("%I:%M %p")
            talk(f"It's {time_now}.")

        elif "search" in command:
            query = command.replace("search", "").strip()
            webbrowser.open(f"https://www.google.com/search?q={query}")

        elif "weather" in command:
            get_weather()

        elif "location" in command or "where am i" in command:
            get_location()

        elif "open" in command:
            app = command.replace("open", "").strip()
            open_app(app)

        else:
            talk("Didn't get that.")


run_niwa()
