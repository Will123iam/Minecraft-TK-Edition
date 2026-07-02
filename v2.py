import tkinter as tk
import json
from dirt import DirtBlock
from tree import OakTreeBlock, OakLeavesBloack
from players import Player
from inventry import Inventry

class WordFile():
    savedWorld = "world1.json"
    def __init__(self):
        self.loadWorld()



    def loadWorld(self):
        with open(self.savedWorld,"r") as file:
            self.world_file = json.load(file)

        print("World File Loaded!")



class MinecraftTK(tk.Tk):
    def __init__(self):
        tk.Tk.__init__(self)
        self.title("Minecraft TK Edition v2")
        self.configure(bg="sky blue")

        self.world = WordFile() #Loads the world file


        #Draws the world

        rows = 0
        for row in self.world.world_file: 
            self.rowconfigure(rows,weight=5,minsize=60)
            rows+=1

        columns=0
        for column in self.world.world_file[0]:
            self.columnconfigure(columns,weight=5,minsize=60)
            columns+=1

        rowy, columnx = 0, -1 
        for row in self.world.world_file:
            print(row)
            for block in row:
                columnx+=1
                if block == 0: 
                    #PlaineTile(self,"sky blue",rowy,columnx)
                    print("Sky")
                elif block == 1:
                    DirtBlock(self,60,60).grid(row=rowy,column=columnx,sticky="nesw")
                elif block == 2:
                    OakTreeBlock(self,60,60).grid(row=rowy,column=columnx,sticky="nesw")
                elif block == 3:
                    OakLeavesBloack(self,60,60).grid(row=rowy,column=columnx,sticky="nesw")
                elif block == 4:
                    tk.Frame(self,bg="yellow").grid(row=rowy,column=columnx,sticky="nesw")


            rowy+=1
            columnx=-1

        #Main Player
        self.p1 = Player(self,50,50)
        self.p1_inventry = Inventry(self,)


        self.geometry("")
        self.resizable(False,False)
                


        







app = MinecraftTK()
app.mainloop()