# Version 2 of Sleep Tracker Programme
from tkinter import * # For Tkinter
from datetime import * # For tracking sleep time
from math import * # For calculating sleep time

# Create Functions

class Nav:
    def __init__(self, location):
        self.goto = location

    def navigate(goto):
        if goto == "Home":
            Home_frame.tkraise()
        elif goto == "Tracker":
            Tracker_frame.tkraise()
        elif goto == "Recommend":
            Recommend_frame.tkraise()

def track_sleep(): # Function to track your sleep time
    try:
        bedtime = datetime.strptime(entry_bedtime.get().strip(), "%H:%M")
        waketime = datetime.strptime(entry_waketime.get().strip(), "%H:%M")
        date_of_sleep = date.fromisoformat(entry_sleepdate.get().strip())
        if date_of_sleep.year > datetime.today().year:
            label_advice.config(text="You Cannot Enter a Future Year")
            return
        if date_of_sleep.month > datetime.today().month:
            label_advice.config(text="You Cannot Enter a Future Month")
            return
        if date_of_sleep.day > datetime.today().day:
            label_advice.config(text="You Cannot Enter a Future Date")
            return
        sleep_duration = waketime - bedtime
        sleep_hours = floor(sleep_duration.seconds / 3600)
        sleep_minutes = floor((sleep_duration.seconds % 3600) // 60)
        sleep_total = str(sleep_hours) + ":" + str(sleep_minutes)
        label_duration.config(text="You Slept:\n" + str(sleep_hours) + " Hours\n" + str(sleep_minutes) + " Minutes\n On " + str(date_of_sleep))
        if sleep_hours >= 12:
            label_advice.config(text="You are getting more than enough sleep")
        elif sleep_hours >= 8:
            label_advice.config(text="You are getting good sleep")
        elif sleep_hours >= 7:
            label_advice.config(text="You are getting alright sleep")
        elif sleep_hours >=6:
            label_advice.config(text="You could be getting more sleep")
        elif sleep_hours >=4:
            label_advice.config(text="You need to be getting more sleep")
        else:
            label_advice.config(text="You REALLY need to sleep longer")
        Data = open("JaydenCotton_Asmt\SleepHistory.txt","a")
        Data.write(str(sleep_hours) + "H, " + str(sleep_minutes) + "M, " + str(date_of_sleep) + "\n")
        Data.close()
    except ValueError:
        label_duration.config(text="")
        label_advice.config(text="Please Enter a Valid Time In 24H Format\nand a Valid Date in (YYYY:MM:DD) Format")
    load_history()

Cache = []
def load_history():
    Data = open("JaydenCotton_Asmt\SleepHistory.txt", "r")
    for Line in Data:
        if Line not in Cache:
            Cache.append(Line)
    label_history.config(text="\n".join(Cache))
    if not Cache:
        label_history.config(text="No Saved Data")

def del_history():
    Cache = []
    label_history.config(text="No Saved Data")
    Data = open("JaydenCotton_Asmt\SleepHistory.txt","w")
    Data.close()
    label_duration.config(text="")
    label_advice.config(text="")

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
Button(navbar, text="Home", font=("Arial", 10), width=17, bg="#1E1E1E", fg="#FFF", command=lambda:Nav.navigate("Home")).grid(row=0, column=0)
Button(navbar, text="Sleep Tracking", font=("Arial", 10), width=17, bg="#1E1E1E", fg="#FFF", command=lambda:Nav.navigate("Tracker")).grid(row=0, column=1)
Button(navbar, text="Sleep Recommendation", font=("Arial", 10), width=17, bg="#1E1E1E", fg="#FFF", command=lambda:Nav.navigate("Recommend")).grid(row=0, column=2)

border_nb = Frame(Window, bg="#FFF")

# Home Frame
Home_frame = Frame(Window, bg="#1E1E1E", height=580, width=437)
Home_frame.grid(row=2, column=0)
Home_frame.grid_propagate(False)
Home_frame.columnconfigure(0, weight=1)
Label(Home_frame, text="Welcome, User!", font=("Arial", 25), bg="#1E1E1E",  fg="#FFF").grid(row=0, column=0, columnspan=2)
Label(Home_frame, text=date.today().strftime('%A') + ", " + str(date.today().day) + " " + date.today().strftime("%B") + " " + str(date.today().year), font=("Arial", 20), bg="#1E1E1E",  fg="#FFF").grid(row=1, column=0, columnspan=2)
Label(Home_frame, text="Past Sleeps", font=("Arial", 15), bg="#1E1E1E", fg="#FFF").grid(row=2, column=0, columnspan=2)
label_history = Label(Home_frame, text="", font=("Arial", 10), bg="#1E1E1E", fg="#FFF")
label_history.grid(row=3, column=0, columnspan=2)
Button(Home_frame, text="Delete History", font=("Arial", 10), width=12, bg="#1E1E1E", fg="#FFF", command=del_history).grid(row=4, column=0, columnspan=2)

# Tracker Frame
Tracker_frame = Frame(Window, bg="#1E1E1E", height=580, width=437)
Tracker_frame.grid(row=2, column=0)
Tracker_frame.grid_propagate(False)
Label(Tracker_frame, text="Sleep Tracking", font=("Arial", 25), bg="#1E1E1E",  fg="#FFF").grid(row=0, column=0, columnspan=2)
Label(Tracker_frame, text="What Time Did You Go To Bed (HH:MM):", font=("Arial", 14), bg="#1E1E1E",  fg="#FFF").grid(row=1, column=0)
entry_bedtime = Entry(Tracker_frame, width=12)
entry_bedtime.grid(row=1, column=1)
Label(Tracker_frame, text="What Time Did You Wake Up (HH:MM):", font=("Arial", 14), bg="#1E1E1E",  fg="#FFF").grid(row=2, column=0)
entry_waketime = Entry(Tracker_frame, width=12)
entry_waketime.grid(row=2, column=1)
Label(Tracker_frame, text="Date of Sleep (YYYY/MM/DD):", font=("Arial", 14), bg="#1E1E1E",  fg="#FFF").grid(row=3, column=0)
entry_sleepdate = Entry(Tracker_frame, width=12)
entry_sleepdate.grid(row=3, column=1)
entry_sleepdate.insert(0,str(date.today()))
Button(Tracker_frame, text="Calculate Sleep", font=("Arial", 10), width=30, bg="#1E1E1E", fg="#FFF", command=track_sleep).grid(row=4, column=0, columnspan=2)
label_duration = Label(Tracker_frame, text="", font=("Arial", 15), bg="#1E1E1E", fg="#FFF")
label_duration.grid(row=5, column=0, columnspan=2)
label_advice = Label(Tracker_frame, text="", font=("Arial", 15), bg="#1E1E1E", fg="#FFF")
label_advice.grid(row=6, column=0, columnspan=2)
entry_bedtime.insert(0,"01:00")
entry_waketime.insert(0,"07:55")

# Recommendations Frame
Recommend_frame = Frame(Window, bg="#1E1E1E", height=580, width=437)
Recommend_frame.grid(row=2, column=0)
Recommend_frame.grid_propagate(False)
Label(Recommend_frame, text="Sleep Recommendation", font=("Arial", 25), bg="#1E1E1E",  fg="#FFF").grid(row=0, column=0, columnspan=2)
Label(Recommend_frame, text="1. Keep a consistent schedule: Go to bed and wake up around the same time each day, including weekends", font=("Arial", 10), bg="#1E1E1E", fg="#FFF", wraplength=435).grid(row=1, column=0)
Label(Recommend_frame, text="2. Create a calming bedtime routine: For the last 30–60 minutes before bed, dim the lights, reduce screen use, and choose relaxing activities such as reading or gentle stretching.", font=("Arial", 10), bg="#1E1E1E", fg="#FFF", wraplength=435).grid(row=2, column=0)
Label(Recommend_frame, text="3. Make the bedroom sleep-friendly: Keep it cool, dark, quiet, and comfortable, and avoid caffeine close to bedtime.", font=("Arial", 10), bg="#1E1E1E", fg="#FFF", wraplength=435).grid(row=3, column=0)
Label(Recommend_frame, text="Not getting enough sleep can have a big impact on the amount of energy you have the next day, and helps your immune system and physical health", font=("Arial", 10), bg="#1E1E1E", fg="#FFF", wraplength=435).grid(row=6, column=0)
Label(Recommend_frame, text="Getting an inadequate amount of sleep can impact your brain concentration and ability to focus. You don't want to be falling asleep in the middle of the day when you're at work or studying", font=("Arial", 10), bg="#1E1E1E", fg="#FFF", wraplength=435).grid(row=7, column=0)

# Display Main Window
Nav.navigate("Home")
load_history()
Window.mainloop()