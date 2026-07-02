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

    def saveWorld(self):
        with open(self.savedWorld, "w") as file:
            json.dump(self.world_file,file)

        print("Game Saved!")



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
                    DirtBlock(self,60,60,rowy,columnx).grid(row=rowy,column=columnx,sticky="nesw")
                elif block == 2:
                    OakTreeBlock(self,60,60,rowy,columnx).grid(row=rowy,column=columnx,sticky="nesw")
                elif block == 3:
                    OakLeavesBloack(self,60,60,rowy,columnx).grid(row=rowy,column=columnx,sticky="nesw")
                elif block == 4:
                    tk.Frame(self,bg="yellow").grid(row=rowy,column=columnx,sticky="nesw")


            rowy+=1
            columnx=-1

        #Main Player
        self.p1 = Player(self,50,50)
        self.p1_inventry = Inventry(self)
        self.p1_inventry.place(relx=0.5,rely=0,anchor="n")


        self.geometry("")
        self.resizable(False,False)

        #Bindings
        self.protocol("WM_DELETE_WINDOW", self.on_close)
        self.bind("<Button-1>",self.placeBlock)


    def on_close(self):
        print("Closing")
        self.world.saveWorld()
        self.destroy()


    def placeBlock(self,e=None):
        print("Placing Block")

        #Grid compute
        row = e.y // 60
        column = e.x // 60

        if row == 0 and column == 0: print("Error")
        else: 
            #Place Block
            self.p1_inventry.blocks[self.p1_inventry.selectedBlock](self,60,60).grid(row=row,column=column)

            #Add changes to the world file
            block_number = 0
            blockName = self.p1_inventry.selectedBlock

            if blockName == "Grass": block_number = 1
            elif blockName == "Oak": block_number = 2
            elif blockName == "Leaves": block_number = 3


            self.world.world_file[row][column] = block_number



                


        







app = MinecraftTK()
app.mainloop()