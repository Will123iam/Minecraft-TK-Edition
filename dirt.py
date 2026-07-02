import tkinter as tk
import random


class DirtBlock(tk.Canvas):
    colours = ["brown4","brown","saddle brown","sandy brown","rosy brown","dim gray","light grey"]
    def __init__(self,win,setx,sety,posy=None,posx=None):
        tk.Canvas.__init__(self,win,bg="brown",width=setx,height=sety,highlightthickness=0,highlightbackground="black")

        self.create_rectangle(65,20, 0, 0, fill="green") #Grass

        self.main = win
        self.posy = posy
        self.posx = posx

        #Draws the colourd blocks
        x = 2
        y = 20
        draw = True
        while draw:
            if x >= setx:
                y+=10
                x=2
            elif y >= sety: draw = False
            else:
                self.createBlock(x,y)
                x+=10

        #Bindings
        self.bind("<Enter>",self.hover)
        self.bind("<Leave>",self.unHover)
        self.bind("<Button-2>",self.deleteBlock)
        

    def createBlock(self,x,y):
        colour = random.choice(self.colours)
        self.create_rectangle(x,y, x+10, y+10, fill=colour)
        print(colour)

    def hover(self,e=None):
        self.config(bg="dark blue")
    
    def unHover(self,e=None):
        self.config(bg="brown")

    def deleteBlock(self,e=None):
        print("Deleting")

        if self.posy and self.posx:
            print(self.posy,self.posx)
            self.main.world.world_file[self.posy][self.posx] = 0

        self.destroy()


