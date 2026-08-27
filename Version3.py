# Version 3 of Sleep Tracker Programme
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
        elif goto == "Settings":
            SettingsWindow = Toplevel(Window)
            SettingsWindow.title("Settings")
            SettingsWindow.geometry("300x100")
            SettingsWindow.resizable(False, False)
            SettingsFrame = Frame(SettingsWindow, bg="#1E1E1E", height=100, width=300)
            SettingsFrame.grid(row=0, column=0)
            SettingsFrame.grid_propagate(False)
            SettingsFrame.columnconfigure(0, weight=1)
            SettingsFrame.columnconfigure(1, weight=1)
            Label(SettingsFrame, text="Username:", font=("Arial", 14), bg="#1E1E1E",  fg="#FFF").grid(row=0, column=0)
            entry_username = Entry(SettingsFrame, width=12)
            entry_username.grid(row=0, column=1)
            Label(SettingsFrame, text="Age:", font=("Arial", 14), bg="#1E1E1E",  fg="#FFF").grid(row=1, column=0)
            entry_userage = Entry(SettingsFrame, width=12)
            entry_userage.grid(row=1, column=1)
            Button(SettingsFrame, text="Save", font=("Arial", 10), width=20, bg="#1E1E1E", fg="#FFF", command=lambda:save_settings(entry_username.get(), entry_userage.get())).grid(row=3, column=0, columnspan=2)

def track_sleep(): # Function to track your sleep time
    try:
        bedtime = datetime.strptime(entry_bedtime.get().strip(), "%H:%M") # Get bedtime from entrybox, make sure it is formatted correctly
        waketime = datetime.strptime(entry_waketime.get().strip(), "%H:%M") # Get waketime from entrybox, make sure it is formatted correctly
        date_of_sleep = date.fromisoformat(entry_sleepdate.get().strip()) # Get date of sleep from entrybox, make sure it is formatted correctly
        if date_of_sleep.year > datetime.today().year: # Check the user has entered a valid year
            label_advice.config(text="You Cannot Enter a Future Year")
            return
        if date_of_sleep.month > datetime.today().month: # Check the user has entered a valid month
            label_advice.config(text="You Cannot Enter a Future Month")
            return
        if date_of_sleep.day > datetime.today().day: # Check the user has entered a valid date
            label_advice.config(text="You Cannot Enter a Future Date")
            return
        sleep_duration = waketime - bedtime # Calculate sleep duration 
        sleep_hours = floor(sleep_duration.seconds / 3600) # Convert sleep duration to hours
        sleep_minutes = floor((sleep_duration.seconds % 3600) // 60) # Convert sleep duration to minutes
        label_duration.config(text="You Slept:\n" + str(sleep_hours) + " Hours\n" + str(sleep_minutes) + " Minutes\n On " + str(date_of_sleep)) # display imn tkinter label
        if sleep_hours >= 12: # check to see what message user needs to be shown based on their hours slept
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
        Data = open("JaydenCotton_Asmt\SleepHistory.txt","a") # open txt file to log sleep
        Data.write(str(sleep_hours) + "H, " + str(sleep_minutes) + "M, " + str(date_of_sleep) + "\n")
        Data.close()
    except ValueError: # if invalid time or date entered, let user know
        label_duration.config(text="")
        label_advice.config(text="Please Enter a Valid Time In 24H Format\nand a Valid Date in (YYYY:MM:DD) Format")
    load_history()

Cache = []
def load_history(): # get history from txt file
    Data = open("JaydenCotton_Asmt\SleepHistory.txt", "r")
    for Line in Data:
        if Line not in Cache:
            Cache.append(Line)
    label_history.config(text="\n".join(Cache))
    if not Cache:
        label_history.config(text="No Saved Data")

def del_history(): # delete history, clearing txt file
    Cache.clear()
    label_history.config(text="No Saved Data")
    Data = open("JaydenCotton_Asmt\SleepHistory.txt","w")
    Data.close()
    label_duration.config(text="")
    label_advice.config(text="")

Settings = []
def load_settings(): # load user settings from txt file
    Settings = []
    Data = open("JaydenCotton_Asmt\SettingsUser.txt","r")
    for Line in Data:
        Fetched = Line
        Settings.append(Fetched.split(",")[0])
        Settings.append(int(Fetched.split(",")[1]))
    Data.close()
    if not Settings: # if not saved data open settings so user can write name and age
        Nav.navigate("Settings")
    else: # if saved data found then show name in home page and age in recommendation page
        label_welcome.config(text="Welcome, " + Settings[0])
        label_age.config(text="Showing Recommendations for age " + str(Settings[1]))
        change_recommendations(Settings[1])

def save_settings(username, age): # save user settings when they enter new ones in settings menu and click save
    if not username == "" or not age == "":
        if int(age) < 13 or int(age) > 99: # check for valid age. if not, show error window
            ErrorWindow = Toplevel(Window)
            ErrorWindow.title("Error")
            ErrorWindow.geometry("200x130")
            ErrorWindow.resizable(False, False)
            EFrame = Frame(ErrorWindow, bg="#1E1E1E", height=130, width=200)
            EFrame.grid(row=0, column=0)
            EFrame.grid_propagate(False)
            EFrame.columnconfigure(0, weight=1)
            Label(EFrame, text="Please Enter an age above 12 and Under 100", font=("Arial", 14), bg="#1E1E1E", fg="#FFF", wraplength=200).grid(row=0, column=0)
            Button(EFrame, text="OK", font=("Arial", 14), bg="#1E1E1E", fg="#FFF", command=lambda:ErrorWindow.destroy()).grid(row=1, column=0)
            return
        Data = open("JaydenCotton_Asmt\SettingsUser.txt", "w") # save settings to txt file if everything is valid
        Data.write(str(username) + "," + str(age))
        Data.close()
        load_settings()

def change_recommendations(age): # find what information to display based on users age
    if age > 31:
        label_rec1.config(text="Try to aim for 7-9 hours every night to be well rested for the next day, for example, at work")
        label_rec2.config(text="Make sure to avoid caffeine closer to night and try to be in bed before 1am when possible at least most days of the week")
        label_rec3.config(text="Try to do something relaxing to wind down before bed if you do not feel tired. If you use your phone use a sleep mode filter to reduce blue light exposure")
    elif age > 18:
        label_rec1.config(text="Try to aim for 7-9 hours every night to be well rested for the next day, for example, university/college or work")
        label_rec2.config(text="Make sure to avoid caffeine/energy drinks at night and try to be in bed before 1am when possible most days of the week. Make a habit of going to bed and getting up at the same time")
        label_rec3.config(text="Keep device usage near bedtime to a minimum or use a night mode/sleep mode filter to reduce blue light exposure")
    elif age > 12:
        label_rec1.config(text="Try to aim for 8-10 hours every night to be well rested for the next day, for example, school or part time job")
        label_rec2.config(text="Make sure to avoid caffeine/energy drinks late at night and try to be in bed before or around midnight when possible on weeknights. Try to go to bed and get up at the same time to keep a schedule")
        label_rec3.config(text="Don't go on your phone before bed or if you do, use a night mode filter to avoid blue light keeping you awake")
        
# Create Main Window
Window = Tk()
Window.title("Sleep Tracker")
Window.geometry("435x700")
Window.resizable(False, False)

# Create Topbar (title bar)
title_frame = Frame(Window, bg="#363636")
title_frame.grid(row=0, column=0)
Label(title_frame, text="Sleep Tracker", font=("Arial", 35), bg="#363636", fg="#FFF").grid(padx=70)

# Create Navbar and Navbuttons
navbar = Frame(Window, bg="#363636")
navbar.grid()
Button(navbar, text="Home", font=("Arial", 10), width=17, bg="#1E1E1E", fg="#FFF", command=lambda:Nav.navigate("Home")).grid(row=0, column=0)
Button(navbar, text="Sleep Tracking", font=("Arial", 10), width=17, bg="#1E1E1E", fg="#FFF", command=lambda:Nav.navigate("Tracker")).grid(row=0, column=1)
Button(navbar, text="Sleep Recommendation", font=("Arial", 10), width=17, bg="#1E1E1E", fg="#FFF", command=lambda:Nav.navigate("Recommend")).grid(row=0, column=2)

# Create Home Frame
Home_frame = Frame(Window, bg="#1E1E1E", height=580, width=437)
Home_frame.grid(row=2, column=0)
Home_frame.grid_propagate(False)
Home_frame.columnconfigure(0, weight=1)
label_welcome = Label(Home_frame, text="Welcome, User!", font=("Arial", 25), bg="#1E1E1E",  fg="#FFF")
label_welcome.grid(row=0, column=0, columnspan=2)
Button(Home_frame, text="⚙️", font=("Arial", 8), width=3, bg="#1E1E1E", fg="#FFF", command=lambda:Nav.navigate("Settings")).grid(row=0, column=1)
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

# Recommendations Frame
Recommend_frame = Frame(Window, bg="#1E1E1E", height=580, width=437)
Recommend_frame.grid(row=2, column=0)
Recommend_frame.grid_propagate(False)
Label(Recommend_frame, text="Sleep Recommendation", font=("Arial", 25), bg="#1E1E1E",  fg="#FFF").grid(row=0, column=0, columnspan=2)
label_age = Label(Recommend_frame, text="Showing Recommendations", font=("Arial", 15), bg="#1E1E1E",  fg="#FFF")
label_age.grid(row=1, column=0, columnspan=2)
label_rec1 = Label(Recommend_frame, text="1. Keep a consistent schedule: Go to bed and wake up around the same time each day, including weekends", font=("Arial", 10), bg="#1E1E1E", fg="#FFF", wraplength=435)
label_rec1.grid(row=2, column=0)
label_rec2 = Label(Recommend_frame, text="2. Create a calming bedtime routine: For the last 30–60 minutes before bed, dim the lights, reduce screen use, and choose relaxing activities such as reading or gentle stretching.", font=("Arial", 10), bg="#1E1E1E", fg="#FFF", wraplength=435)
label_rec2.grid(row=3, column=0)
label_rec3 = Label(Recommend_frame, text="3. Make the bedroom sleep-friendly: Keep it cool, dark, quiet, and comfortable, and avoid caffeine close to bedtime.", font=("Arial", 10), bg="#1E1E1E", fg="#FFF", wraplength=435)
label_rec3.grid(row=4, column=0)
Label(Recommend_frame, text="Not getting enough sleep can have a big impact on the amount of energy you have the next day, and helps your immune system and physical health", font=("Arial", 10), bg="#1E1E1E", fg="#FFF", wraplength=435).grid(row=5, column=0)
Label(Recommend_frame, text="Getting an inadequate amount of sleep can impact your brain concentration and ability to focus. You don't want to be falling asleep in the middle of the day when you're at work or studying", font=("Arial", 10), bg="#1E1E1E", fg="#FFF", wraplength=435).grid(row=6, column=0)

# Start on home page, load history and settings, and open main window
Nav.navigate("Home")
load_history()
load_settings()
Window.mainloop()