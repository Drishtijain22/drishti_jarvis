import speech_recognition as sr 
import webbrowser
import asyncio
import edge_tts
import pygame
import time 

r = sr.Recognizer()
async def speak(text):
    communicate = edge_tts.Communicate(
        text=text,
        voice="en-US-AriaNeural"
    )

    await communicate.save("voice.mp3")

    pygame.mixer.init()
    pygame.mixer.music.load("voice.mp3")
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        await asyncio.sleep(0.1)






def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open instagram" in c.lower():
        webbrowser.open("https://instagram.com")    
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    
    
if __name__ == "__main__" :
    asyncio.run(speak("Initializing Jarvis"))
    
 
    while True:
        r = sr.Recognizer()
        

        print("recognizing...")

        try:
            with sr.Microphone() as source:
                print("listening!...")
                audio = r.listen(source, timeout = 2,phrase_time_limit=1)
            word = r.recognize_google(audio)
            print("Recognized: ",word)
            
            if(word.lower() == "jarvis"):
                asyncio.run(speak("Yes, I am listening"))

                

                import time
                time.sleep(2)

                print("jarvis active...")

                with sr.Microphone() as source:
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                processCommand(command)
        except Exception as e:
            print("Error: {0}",format(e))          





