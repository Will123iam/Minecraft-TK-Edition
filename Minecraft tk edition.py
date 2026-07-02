import tkinter as tk
from dirt import DirtBlock
from tree import OakTreeBlock, OakLeavesBloack, BasicTree


class Player(tk.Canvas):
    otherAction = False
    def __init__(self,win,setx,sety):
        tk.Canvas.__init__(self,win,bg="black",width=setx,height=sety,highlightthickness=0)
        self.place(x=10,y=0)

        self.main = win
        self.y = 0
        self.x = 10
        

        self.moveDown()

        #Bindings
        self.bind_all("<space>",self.jumpAction)
        self.bind_all("<Right>",self.moveRight)
        self.bind_all("<Left>",self.moveLeft)



    def moveDown(self):
        if self.y < self.main.winfo_height() - 100 and not self.otherAction:
            self.place_configure(y=self.y)
            self.y+=5

        elif self.y > self.main.winfo_height() - 90 and not self.otherAction: 
            self.y-= 200
            self.place_configure(y=self.y)

        self.after(20,self.moveDown)

    def jumpAction(self,e=None):
        self.otherAction = True

        for x in range(25):
            self.y-=7
            self.place_configure(y=self.y)
            self.update()
                
        self.otherAction = False

    def moveRight(self,e=None):
        for x in range(5):
            self.x+=5
            self.place_configure(x=self.x)
            self.update()


    def moveLeft(self,e=None):
        for x in range(5):
            self.x-=5
            self.place_configure(x=self.x)
            self.update()

        

class Inventry(tk.Toplevel):
    items = ["dirt","","","","","","","",""]
    def __init__(self,win):
        tk.Toplevel.__init__(self,win)
        self.title("Inventry")
        self.config(bg="gray")

        for x in range(9): self.columnconfigure(x,weight=5)
        self.rowconfigure(0,weight=50)

        column = 0
        for item in self.items: 
            self.inventryBox(column,item)
            column+=1

        self.geometry("")


    def inventryBox(self,column,item):
        item_frame = tk.Frame(self,bg="ivory4",bd=5,relief="raised")
        item_frame.grid(row=0,column=column,sticky="nesw")

        
    





class MainApp(tk.Tk):
    full = 0
    def __init__(self):
        tk.Tk.__init__(self)
        self.title("Minecraft TK Edition")
        self.config(bg="sky blue")

        #self.hight = self.winfo_height()

        #The grownd
        self.ground_frame = tk.Frame(self,bg="green")
        self.ground_frame.pack(side="bottom")
        self.drawGround()
        

        #Player
        self.mainPlayer = Player(self,50,50)
        
        #Inventry
        self.inventry = Inventry(self)

        #Tree Bloack
        #OakTreeBlock(self,60,60).place(relx=0.5,rely=0.5)
        #OakLeavesBloack(self,60,60).place(relx=0.5,rely=0.4)
        BasicTree(self,3).place(y=200,x=200)
        

        self.geometry("")

        #Bindings
        self.bind("<Configure>",self.drawGround)

    def drawGround(self,e=None):
        while self.full < self.winfo_width()-30: 
            DirtBlock(self.ground_frame,60,60).pack(side="left") 
            self.full+=60



app = MainApp()
app.mainloop()

        
