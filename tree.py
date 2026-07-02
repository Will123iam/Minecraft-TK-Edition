import tkinter as tk
import random

class OakTreeBlock(tk.Canvas):
    colours = ["firebrick4","saddle brown","saddle brown","saddle brown","saddle brown","saddle brown","OrangeRed4"]
    def __init__(self,win,setx,sety):
        tk.Canvas.__init__(self,win,bg="OrangeRed4",width=setx,height=sety,highlightthickness=0)

        self.x = 0
        self.y = 0

        while self.x < setx:
            self.createLine(sety)
            self.x+=5

    def createLine(self,sety):
        colour = random.choice(self.colours)
        self.create_rectangle(self.x,0,self.x+2,sety,fill=colour,outline=colour)

class OakLeavesBloack(tk.Canvas):
    colours = ["dark green","dark olive green","saddle brown","sea green","green"]
    def __init__(self,win,setx,sety):
        tk.Canvas.__init__(self,win,bg="green",width=setx,height=sety,highlightthickness=0)

        x = 2
        y = 0
        draw = True
        while draw:
            if x >= setx:
                y+=10
                x=2
            elif y >= sety: draw = False
            else:
                self.createBlock(x,y)
                x+=10

    def createBlock(self,x,y):
        colour = random.choice(self.colours)
        self.create_rectangle(x,y, x+10, y+10, fill=colour)
        print(colour)


class BasicTree(tk.Frame):
    def __init__(self,win,hight):
        tk.Frame.__init__(self,win,bg="sky blue")

        for x in range(3): self.columnconfigure(x,weight=5)
        for x in range(2+hight): self.rowconfigure(x,weight=5)

        OakLeavesBloack(self,60,60).grid(row=0,column=1) #Lazy
        OakLeavesBloack(self,60,60).grid(row=1,column=0)
        OakLeavesBloack(self,60,60).grid(row=1,column=1)
        OakLeavesBloack(self,60,60).grid(row=1,column=2)
        for log in range(hight): OakTreeBlock(self,60,60).grid(column=1,row=log+2)
        
        

