# Minecraft TK Edition
Play a mini skimmed down version Minecraft within tkinter. This is a novalty game and is just a fun project.

Developing this game I have learnt how to turn a 2D array into a world map which the player can interact with.

## Downloading and Playing
Clone the repository and run the "v2.py" file. This version is better than the first one, and the frist one might not even work any more.
The game will open up a grid of pickles, each 60x60. Note you can go into the code and change this if you would like it to fit your screen better.

 <img width="1312" height="980" alt="Screenshot 2026-07-03 at 8 53 53 am" src="https://github.com/user-attachments/assets/9e275a88-9d22-4c17-843d-121a2629aebf" />

## How to play the game
This section shows off all the features within the game.

#### Features include:
- Moving your character up, down, left or right
- Selecting a block from within the inventry
- Braking & placing blocks
- Saving changes to the world file

### Moving around
To move around the world on your screen, simply use the arrow keys on your keybaord. To move side to side, press the left / right arrow keys.
To jump, press the up arrow key. You can only jump twice at one time. Going down in automatic as it is part of gravity.

### Selecting blocks / Inventry
Allong the top of your screen, you should see a gray bar with some blocks in it. To choose a block, simply click it with the left mouse button.
The block you have chosen will show up next to your character, in its hand.


<img width="472" height="68" alt="Screenshot 2026-07-03 at 9 09 06 am" src="https://github.com/user-attachments/assets/9cd914b2-6d23-4e76-87fb-0517ddef0e60" />
<img width="106" height="78" alt="Screenshot 2026-07-03 at 9 09 26 am" src="https://github.com/user-attachments/assets/f8173d9e-37fc-476e-8076-decaa6aaac45" />

### Braking / Placing blocks
To brake a block simply move your mouse to the block you would like to brake and right click it. The block will instantly disappear.

Now, to place a block, simply move to the postion you would like the block to be and left click. The block you have selected from within your inventry is placecd
where you selected.

### Saving your world
Your world is saved as a json file contatining a 2D array. When you press the close button on the window, the game automatically saves the changes to the file 
before closing. 

If you would like to make the world smaller or larger, this is where to do it. Each row in the array is an additional row in the world. Each column on each row is
a column within the world as well. 

#### Each block as its own code:
- 0 = Sky
- 1 = Grass
- 2 = Oak Log
- 3 = Leaves
- 4 = Sun

