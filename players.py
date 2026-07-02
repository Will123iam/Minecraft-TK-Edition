import tkinter as tk

class Player(tk.Canvas):
    gravityValue = 5
    jump = 0
    def __init__(self,win,setx,sety):
        tk.Canvas.__init__(self,win,bg="black",width=setx,height=sety,highlightthickness=0)
        self.place(x=10,y=0)

        #Eyes
        self.create_rectangle(10,10,20,20,fill="white")
        self.create_rectangle(30,10,40,20,fill="white")

        #Mouth
        self.create_rectangle(10,30,30,40,fill="antique white")

        self.main = win
        self.x = 10
        self.y = 0

        self.gravity() #Enables gravity on the player


        #Bindings
        self.bind_all("<Up>",self.jumpAction)
        self.bind_all("<Right>",self.moveRight)
        self.bind_all("<Left>",self.moveLeft)


    def gravity(self):
        if self.y < self.main.winfo_height() - 100:
            self.y+=self.gravityValue
            self.place_configure(y=self.y)
        elif self.jump > 0:
            self.jump-=1

        self.after(10,self.gravity)

    def jumpAction(self,e=None):
        if self.jump < 2:
            self.jump+=1
            temp = self.gravityValue
            self.gravityValue = 0

            for x in range(20):
                self.y-=4
                self.place_configure(y=self.y)
                self.update()

            self.gravityValue = temp

        print(self.jump)

    def moveRight(self,e=None):
        for x in range(3):
            self.x+=4
            self.place_configure(x=self.x)
            self.update()

    def moveLeft(self,e=None):
        for x in range(3):
            self.x-=4
            self.place_configure(x=self.x)
            self.update()




    