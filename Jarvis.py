

import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import os
import keyboard
import comtypes.client
from click import prompt
from speech_recognition.recognizers import google
import google.generativeai as genai


genai.configure(api_key="AIzaSyC92nZeA_8uHpf1MzyGX1P7XlujNI_4KjA")
model = genai.GenerativeModel('gemini-flash-latest')
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty( 'voice', voices[0].id )

def generative_content(query):
    response=model.generate_content(query)
    return response.text




def wishme():
    hour = int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak("Good Morning")
    elif hour>=12 and hour<18:
        speak("Good Afternoon")
    else:
        speak("Good Evening")

    speak("I am jarvis,How can I help you?")

def takeCommand():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold=1
        audio=r.listen(source)

    try:
        print("Recognizing...")
        query=r.recognize_google(audio,language='en-in')
        print(f"User said: {query}\n")

    except Exception as e:
        print("Say that again please...")
        speak("Say that again please...")
        return "None"
    return query

def speak(audio):

    if len(audio)>40:
        sentences=audio.split(".")
        for sentence in sentences:
            if keyboard.is_pressed("s"):
                print("stop speaking")
                break

            if sentence.strip():
                engine.say(sentence)
                engine.runAndWait()
    else:
            engine.say(audio)
            engine.runAndWait()


if __name__=="__main__":

    wishme()
while True:
    query=takeCommand().lower()

    if 'open wikipedia' in query:
        speak("Searching Wikipedia...")
        query = query.replace("wikipedia","")
        results = wikipedia.summary(query,sentences=2)
        speak("According to Wikipedia...")
        print(results)
        speak(results)

    elif 'open google' in query:
        speak("Opening Google")
        query=query.replace("open google","")
        results = google.GoogleResponse(query,sentences=5)

        webbrowser.open("google.com")

    elif 'open youtube' in query:
        webbrowser.open("youtube.com")

    elif "open instagram" in query:
        webbrowser.open("instagram.com")

    elif "open gmail" in query:
        webbrowser.open("gmail.com")
        send_mail=""

    elif "play music" in query:
        musicdir="E:\\songs"
        songs=os.listdir(musicdir)
        print(songs)
        os.startfile(os.path.join(musicdir,songs[0]))

    elif "open github" in query:
        webbrowser.open("github.com")

    elif "stop" in query:
        speak("Good Bye ... See you again!")
        break

    elif "gemini" in query:

        speak("You are speaking to gemini and how can i help you?")
        print("You are speaking to gemini and how can i help you?")

        while True:
            query=takeCommand().lower()

            if 'stop' in query or 'exit' in query or 'quit' in query:
                speak("you are getting out from gemini")
                break
            elif "none" in query:
                continue

            else:
                response=generative_content(query)
                clear_response=response.replace("*"," ")
                print(f"Gemini: {clear_response}")
                speak(clear_response)







    else:
        print("Sorry, I didn't understand")

