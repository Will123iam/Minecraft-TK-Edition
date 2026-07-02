import tkinter as tk
from dirt import DirtBlock
from tree import OakTreeBlock, OakLeavesBloack




class BlockInventry(tk.Frame):
    def __init__(self,win,slot,column):
        tk.Frame.__init__(self,win,bg="ivory4",bd=5,relief="raised")
        self.grid(row=0,column=column,sticky="nesw")
        self.icon = win.blocks[slot](self,40,40)
        self.icon.pack(fill="both")

        self.block = slot
        self.main = win

        #Bindings
        self.icon.bind("<Button-1>",self.selectBlock)


    def selectBlock(self,e=None):
        print("Clicked",self.block)
        self.main.selectedBlock = self.block
        self.main.showSelectedBlock()


class Inventry(tk.Frame):
    slots = []
    blocks = {
        "Grass": DirtBlock,
        "Leaves": OakLeavesBloack,
        "Oak": OakTreeBlock
    }
    selectedBlock = "Grass"
    selectedIcon = None


    def __init__(self,win):
        tk.Frame.__init__(self,win,bg="gray")

        self.main = win

        for x in range(9): self.columnconfigure(x,weight=5,minsize=50)
        self.rowconfigure(0,weight=10,minsize=50)

        column=0
        for slot in self.blocks:
            temp = BlockInventry(self,slot,column)
            self.slots.append([slot,temp])
            column+=1

    def showSelectedBlock(self):
        if self.selectedIcon: self.selectedIcon.destroy()
        self.selectedIcon = self.blocks[self.selectedBlock](self.main,30,30)
        x = self.main.p1.winfo_rootx()
        y = self.main.p1.winfo_rooty()

        self.selectedIcon.place(x=x+35,y=y-35)

        self.updateBlockPosition()

    def updateBlockPosition(self):
        x = self.main.p1.winfo_rootx()
        y = self.main.p1.winfo_rooty()

        self.selectedIcon.place(x=x+35,y=y-35)

        self.after(10,self.updateBlockPosition)


