import pyautogui as pg
import customtkinter as ctk
import time as t
import logging
import random
logging.basicConfig(level=logging.INFO, filename='C:\\Users\\shaur\\OneDrive\\Desktop\\DynoCodes\\.vscode\\GarbageReports.txt', filemode='a', format='%(asctime)s - %(levelname)s - %(message)s')
app = ctk.CTk()
app.geometry("500x550")
verdict = ctk.BooleanVar(value=False)
stop1 = ctk.BooleanVar(value=False)
colors = ["green","red","black","blue","indigo","purple","white","yellow"]
t = -150
#The Valt
Units = ["Millisecond","Second"]
store = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z','Enter','Shift', 'F1', 'F2', 'F3', 'F4', 'F5', 'F6', 'F7', 'F8', 'F9', 'F10', 'F11', 'F12', '1', '2', '3', '4', '5', '6', '7', '8', '9', 'up', 'down', 'left', 'right']
#Software
def start():
    if not verdict.get():
        start.configure(fg_color= (random.choice(colors)))
        animate()
        start.configure(state=ctk.DISABLED)
        app.after(2000,Begin)
        stop1.set(False)
        stop.place(x=470,y=75)
def Begin():
    global verdict
    global stop1
    if stop1.get() == False:
        verdict.set(True)
        clickstart()
    else:
        verdict.set(False)
        start.configure(state=ctk.NORMAL)
def clickstart():
    try:
        a = timedown.get()
        if a == "Millisecond":
            if verdict.get():
                press = dropdown.get()
                pg.press(press)
                app.after(int(key2.get()),Begin)
        elif a =="Second":
            if verdict.get():
                press = dropdown.get()
                pg.press(press)
                app.after(int(key2.get())*1000,Begin)
    except Exception as e:
        print (e)
        print("Error detected!")
        logging.error(f"Error detected while processing . Related to {e} Error!")
        stop1.set(False)
        verdict.set(False)
        stop.place_forget()
        haltframe.place(x=190,y=326)
        halt.configure(text="ERROR : Fill the time")
        halt.place(x=210,y=330)
        app.after(2000,message)
        start.configure(state=ctk.NORMAL)
def clickstop():
    stop1.set(True)
    stop.place_forget()
def message():
    haltframe.place_forget()
    halt.place_forget() 
def nap():
    global t
    move.place(x=t,y=300)
    strike()
def animate():
    global t
    app.after(1,nap)
def strike():
    global t
    if t!=730:
        t+=1
        animate()
    else:
        t = -150
###GUI TIMEEEE YAYAYA
app.geometry("720x500")
app.title("AutoLife")
start = ctk.CTkButton(app,text= "Start",font= ("Arial",40) ,height=60,width=200,fg_color="Green",command = start)
start.place(x=50,y=75)
stop = ctk.CTkButton(app,text= "Stop",font= ("Arial",40) ,height=60,width=200,fg_color="Red",command = clickstop)
app.attributes("-alpha", 0.9)
app.attributes("-topmost", True)
app.resizable(False, False)

#KEY
frame = ctk.CTkFrame(app,height=75 ,width=280)
frame.place(x=25,y=180)
label = ctk.CTkLabel(app,text="Key :",font=("Arial",30))
label.place(x=30,y=200)
label.configure(fg_color= "transparent")
dropdown = ctk.CTkOptionMenu(app ,values=store,height=40,width=150)
dropdown.place(x=115,y=197)
#TIME
frame2 = ctk.CTkFrame(app,height=75 ,width=370)
frame2.place(x=340,y=180)
label2 = ctk.CTkLabel(app,text="Delay time : ",font=("Arial",30))
label2.place(x=350,y=200)
key2 =ctk.CTkEntry(app,height=40,width=60)
key2.place(x=520,y=200)
timedown = ctk.CTkOptionMenu(app ,values=Units,width=46,height=38)
timedown.place(x=590,y=200)
#Something
haltframe = ctk.CTkFrame(app, height = 40, width= 310)
halt = ctk.CTkLabel(app,text="Error Detected!" ,font=("Arial",30))
#AniMatE
move = ctk.CTkLabel(app,text="START!",font=("Arial",60))
app.mainloop()
