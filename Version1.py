# Version 1 of Sleep Tracker Programme
from tkinter import *
from datetime import *
from math import *

# Create Functions
def nav_home(): # Home button navigation
    Home_frame.tkraise()

def nav_tracker(): # Tracker button navigation
    Tracker_frame.tkraise()

def nav_recommend(): # Sleep Recommendation button navigation
    Recommend_frame.tkraise()

def track_sleep(): # Function to track your sleep time
    try:
        bedtime = datetime.strptime(entry_bedtime.get().strip(), "%H:%M")
        waketime = datetime.strptime(entry_waketime.get().strip(), "%H:%M")
        sleep_duration = waketime - bedtime
        sleep_hours = floor(sleep_duration.seconds / 3600)
        sleep_minutes = floor((sleep_duration.seconds % 3600) // 60)
        sleep_total = str(sleep_hours) + ":" + str(sleep_minutes)
        label_duration.config(text="You Slept:\n" + str(sleep_hours) + " Hours\n" + str(sleep_minutes) + " Minutes")
        if sleep_hours >= 12:
            label_advice.config(text="You are getting more than enough sleep")
        elif sleep_hours >= 8:
            label_advice.config(text="You are getting good sleep")
        elif sleep_hours >=6:
            label_advice.config(text="You could be getting more sleep")
        elif sleep_hours >=4:
            label_advice.config(text="You need to be getting more sleep")
        else:
            label_advice.config(text="You REALLY need to sleep longer")
    except ValueError:
        label_duration.config(text="")
        label_advice.config(text="Please Enter a Valid Time In 24H Format")
    
# Create Main Window
Window = Tk()
Window.title("Sleep Tracker")
Window.geometry("435x700")
Window.resizable(False, False)

# Create Topbar
title_frame = Frame(Window, bg="#363636")
title_frame.grid(row=0, column=0)
Label(title_frame, text="Sleep Tracker", font=("Arial", 35), bg="#363636", fg="#FFF").grid(padx=70)

border_tn = Frame(Window, bg="#FFF")

# Create Navbar
navbar = Frame(Window, bg="#363636")
navbar.grid()
Button(navbar, text="Home", font=("Arial", 10), width=17, bg="#1E1E1E", fg="#FFF", command=nav_home).grid(row=0, column=0)
Button(navbar, text="Sleep Tracking", font=("Arial", 10), width=17, bg="#1E1E1E", fg="#FFF", command=nav_tracker).grid(row=0, column=1)
Button(navbar, text="Sleep Recommendation", font=("Arial", 10), width=17, bg="#1E1E1E", fg="#FFF", command=nav_recommend).grid(row=0, column=2)

border_nb = Frame(Window, bg="#FFF")

# Home Frame
Home_frame = Frame(Window, bg="#1E1E1E", height=580, width=437)
Home_frame.grid(row=2, column=0)
Home_frame.grid_propagate(False)
Label(Home_frame, text="Welcome, User!", font=("Arial", 25), bg="#1E1E1E",  fg="#FFF").grid()
Label(Home_frame, text=date.today(), font=("Arial", 15), bg="#1E1E1E",  fg="#FFF").grid()

# Tracker Frame
Tracker_frame = Frame(Window, bg="#1E1E1E", height=580, width=437)
Tracker_frame.grid(row=2, column=0)
Tracker_frame.grid_propagate(False)
Label(Tracker_frame, text="Sleep Tracking", font=("Arial", 25), bg="#1E1E1E",  fg="#FFF").grid(row=0, column=0, columnspan=2)
Label(Tracker_frame, text="What Time Did You Go To Bed (HH:MM):", font=("Arial", 15), bg="#1E1E1E",  fg="#FFF").grid(row=1, column=0)
entry_bedtime = Entry(Tracker_frame, width=9)
entry_bedtime.grid(row=1, column=1)
Label(Tracker_frame, text="What Time Did You Wake Up (HH:MM):", font=("Arial", 15), bg="#1E1E1E",  fg="#FFF").grid(row=2, column=0)
entry_waketime = Entry(Tracker_frame, width=9)
entry_waketime.grid(row=2, column=1)
Button(Tracker_frame, text="Calculate Sleep", font=("Arial", 10), width=30, bg="#1E1E1E", fg="#FFF", command=track_sleep).grid(row=3, column=0, columnspan=2)
label_duration = Label(Tracker_frame, text="", font=("Arial", 15), bg="#1E1E1E", fg="#FFF")
label_duration.grid(row=4, column=0, columnspan=2)
label_advice = Label(Tracker_frame, text="", font=("Arial", 15), bg="#1E1E1E", fg="#FFF")
label_advice.grid(row=5, column=0, columnspan=2)

# Recommendations Frame
Recommend_frame = Frame(Window, bg="#1E1E1E", height=580, width=437)
Recommend_frame.grid(row=2, column=0)
Recommend_frame.grid_propagate(False)
Label(Recommend_frame, text="Sleep Recommendation", font=("Arial", 25), bg="#1E1E1E",  fg="#FFF").grid(row=0, column=0, columnspan=2)
Label(Recommend_frame, text="1. Keep a consistent schedule: Go to bed and wake up around the same time each day, including weekends", font=("Arial", 10), bg="#1E1E1E", fg="#FFF", wraplength=440).grid(row=1, column=0)
Label(Recommend_frame, text="2. Create a calming bedtime routine: For the last 30–60 minutes before bed, dim the lights, reduce screen use, and choose relaxing activities such as reading or gentle stretching.", font=("Arial", 10), bg="#1E1E1E", fg="#FFF", wraplength=440).grid(row=2, column=0)
Label(Recommend_frame, text="3. Make the bedroom sleep-friendly: Keep it cool, dark, quiet, and comfortable, and avoid caffeine close to bedtime.", font=("Arial", 10), bg="#1E1E1E", fg="#FFF", wraplength=440).grid(row=3, column=0)

# Display Main Window
nav_home()
Window.mainloop()
