import tkinter as tk
import random


class DirtBlock(tk.Canvas):
    colours = ["brown4","brown","saddle brown","sandy brown","rosy brown","dim gray","light grey"]
    def __init__(self,win,setx,sety):
        tk.Canvas.__init__(self,win,bg="brown",width=setx,height=sety)
        self.pack()

        self.create_rectangle(65,20, 0, 0, fill="green") #Grass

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
        

    def createBlock(self,x,y):
        colour = random.choice(self.colours)
        self.create_rectangle(x,y, x+10, y+10, fill=colour)
        print(colour)




class MainApp(tk.Tk):
    def __init__(self):
        tk.Tk.__init__(self)
        self.title("Minecraft TK Edition")

        DirtBlock(self,60,60)


app = MainApp()
app.mainloop()

        
