import speech_recognition as sr
import webbrowser
from gtts import gTTS
from playsound import playsound
import os
import musicLibrary

def speak(text):
    tts = gTTS(text=text, lang='en')
    filename = "voice.mp3"

    tts.save(filename)
    playsound(filename)

    try:
        os.remove(filename)
    except:
        pass

def processCommand(c):
    command = c.lower().strip()

    if "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://google.com")

    elif "open facebook" in command:
        speak("Opening Facebook")
        webbrowser.open("https://facebook.com")

    elif "open instagram" in command:
        speak("Opening Instagram")
        webbrowser.open("https://instagram.com")

    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif command.startswith("play "):
        song = command[5:].strip()

        if song in musicLibrary.music:
            speak("Playing " + song)
            link = musicLibrary.music[song]
            webbrowser.open(link)
        else:
            speak("Sorry, I could not find that song.")
    
    elif command in ["exit", "quit", "stop jarvis"]:
        speak("Shutting down. Goodbye!")
        return False

    else:
        speak("Sorry, I don't know how to do that yet.")
    
    


if __name__ == "__main__":

    speak("Initializing Jarvis")

    r = sr.Recognizer()

    while True:

        try:
            with sr.Microphone() as source:
                print("Listening for wake word...")
                audio = r.listen(source, timeout=5)

            word = r.recognize_google(audio)

            print("Recognized:", word)

            if "drishti" in word.lower():

                speak("Yes, I am listening")

                with sr.Microphone() as source:
                    print("Jarvis active...")
                    audio = r.listen(source)

                command = r.recognize_google(audio)

                print("Command:", command)

                if processCommand(command) is False:
                    break

        except sr.WaitTimeoutError:
            pass

        except sr.UnknownValueError:
            print("Sorry, I could not understand.")

        except sr.RequestError as e:
            print("Speech recognition service error:", e)

        except Exception as e:
            print("Error:", repr(e))