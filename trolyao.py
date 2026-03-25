import speech_recognition
import os
import subprocess

from datetime import date
from datetime import datetime
import speech_recognition
import pyttsx3


robot_brain = ""

robot_ear = speech_recognition.Recognizer() 
with speech_recognition.Microphone() as mic:
    print("Robot: I'm Listening")
    #lọc tiếng ồn
    robot_ear.adjust_for_ambient_noise(mic, duration = 0.5)
    #giảm thời gian chờ để câu nói nhanh hơn
    robot_ear.pause_threshold = 0.8
    audio = robot_ear.listen(mic)



try:
    you = robot_ear.recognize_google(audio)
except:
    you = " "

print("You: " + you)

if you == "":
    robot_brain = "I can't hear you, try again"
elif "hello" in you: 
    robot_brain = "Hello Huu Anh"
elif "today" in you:
   today = date.today()
   robot_brain = today.strftime("%B %d, %Y")
elif "time" in you:
    now = datetime.now()
    robot_brain = now.strftime("%H hours %M minutes %S seconds")
elif "president" in you:
    robot_brain = "Donald Trump"
else:
    robot_brain = "I'm fine thank you and you"


print("Robot: " + robot_brain)
robot_mouth = pyttsx3.init()
robot_mouth.say(robot_brain)
robot_mouth.runAndWait()

subprocess.run(["say", robot_brain])

