import tkinter as tk
import random
root = tk.Tk()
def clear_screen():
    for widget in root.winfo_children():
         widget.destroy()
def freeze(time):
    root.after(time, lambda: delay_var.set(True))
    root.wait_variable(delay_var)
    delay_var.set(False)
def press(event):
    if event.keysym in keys:
        keys[event.keysym] = True
def release(event):
    global up_counter
    if event.keysym in keys:
         keys[event.keysym] = False
    if event.keysym == "Up":
        keys["Up"] = False
def move():
    
    global base, game, health, h, screen, up_counter, up
    if game == False:
         return
    character.itemconfig("health", text=f"Health: {health}")
   
    chx = 0
    chy = 0
    p = 0
    play = character.coords("person")
    y = play[3]
    x = play[2]
    x2 = play[0]
    if y == base:
        chy = 0
        up_counter = 0
    if up == False:
        if base == y:
            up = True
    if not keys["Up"] and base > y:
        up = False
    if keys["Up"]and up == True:
        
        chy -= 15
        p = 1
   
    if keys["Left"]:
        chx -= 10
        p = 2
    if keys["Right"]:
        p = 3
        chx += 10
    averx = x/2 + x2/2
    x2 = x - 100
    if screen == True:
        if 850<y<=900:
            if (850 <= averx <= 1050) or (500 <= averx <= 700):
                chy = abs(y - 850)
                chy = -chy
        if 825<y<=900:
            if (1150 <= averx <= 1600) or (1700 <= averx <= 2000):
                chy = abs(y - 825)
                chy = -chy
        if y > base - 400 and p == 1:
            character.move("person", chx, chy)
        elif p == 2:
            if x2 != 700 and x2 != 1050 or x2 != 1600 or x2 != 2000 or x2 == 700 and y < 850 or x2 == 1050 and y < 850 or x2 == 1600 and y < 825 or x2 == 2000 and y < 825:
                character.move("person", chx, chy)
        elif p == 3:
            if x != 500 and x != 850 and x != 1150 and x != 1750 or x == 500 and y < 850 or x == 850 and y < 850 or x == 1150 and y < 825 or x == 1750 and y < 825:
                character.move("person", chx, chy)
        if abs(y - 850) <= 10 and (850 <= averx <= 1050) or abs(y - 850) <= 10 and (500 <= averx <= 700):
        
            base = 850
        elif abs(y - 825) <= 10 and (1150 <= averx <= 1600) or abs(y - 825) <= 10 and (1700 <= averx <= 2000):
        
            base = 825
        else:
            base = 900
    if screen == False:
        base = 900
        character.move("person", chx, chy)
        
        
    root.after(10, move)
up = True
def gravity():
    global base, game
    if game == False:
        return
    play = character.coords("person")
    y = play[3]
    x = play[2]
    x2 = play[0]
    averx = x/2 + x2/2
    if y < base:
        v = abs(base - y)
        if v < 150:
            v = v/11
        elif v>= 150 and (500 <= averx <= 700):
            v = 50
            v = abs(850 - y)
        character.move("person", 0, v)
    root.after(10, gravity)

def lava():
    global game, health, d, screen
    if game == False:
        return
    if health <= 0:
        game = False
        clear_screen()
        g_o = tk.Label(root, text="Game Over", bg="#87ceeb", font=("Arial", 100))
        root.configure(bg="#87ceeb") 
        g_o.pack(pady=500)
    play = character.coords("person")
    y = play[3]
    x = play[2]
    x2 = play[0]
    if screen == False:
        if (y >= 850):
            if 300<x<2000:
                d += 1
                if d >= 10:
                    health -= 10
                    d = 0
        root.after(10, lava)
        return
   
    if (y >= 850):
        if (701 <= x <= 850) or (1050 <= x2 <= 2000):
            d += 1
            if d >= 10:
                health -= 10
                d = 0
    
    root.after(10, lava)

def enemy():
    global enemy_movement, health, enemy1, l, game, screen
    if game == False:
        return
    if screen == False:
        return
    enemyto()
    if l >= 2:
        play = character.coords('person')
        enemy1_lava = character.coords('enemy')
    
        xpl = play[0]
        x2pl = play[2]
        x = enemy1_lava[0]
        x2 = enemy1_lava[2]
        averen1m = (x+x2)/2
    
        e1m = 0
   
    
        if xpl <= averen1m <= x2pl:
            health -= 2
        if x == 850:
            e1m += 5
        elif x2 == 1050:
            e1m -= 5
        else:
            e1m = random.choice(enemy_movement)
        if keys['e'] and xpl <= averen1m <= x2pl:
            health += 10
            character.delete(enemy1)
            l = 1
        character.move("enemy", e1m, 0)
    root.after(100, enemy)
def enemyto():
    global enemy2, j, health, game, screen
    if game == False:
        return
    if screen == False:
        return
    if j >= 1:
        play = character.coords('person')
        enemy2_lava = character.coords('enemy2')
        xa = enemy2_lava[0]
        x2a = enemy2_lava[2] 
        xpl = play[0]
        x2pl = play[2]
        averen2m = (xa + x2a)/2
        if xpl <= averen2m <= x2pl:
                health -= 2
        e2m = 0
    
        if xa == 1150:
            e2m += 5
        elif x2a == 1600:
            e2m -= 5
        else:
            e2m = random.choice(enemy_movement)    
    
        if keys['e'] and xpl <= averen2m <= x2pl:
            health += 10
            character.delete(enemy2)
            j = 0
    
    
        character.move("enemy2", e2m, 0)
        
    
def new_screen():
    global k, character, health, screen, game
    if game == False:
        return
    if character.winfo_exists():
        play = character.coords("person")
        x2 = play[2]
    
        if 2000 <= x2 <= 4000 and k == 1:
            screen = False
            k = 2
            clear_screen()
            x = 5
            y =  650
            x2 = 105
            y2 = 900
            character = tk.Canvas(root, width=2000, height=900, bg="#87ceeb",highlightthickness=0)
            character.pack()
        
            ground = tk.Canvas(root, width=2000, height=300, bg="#4caf50", highlightthickness=0)
            ground.pack(side="bottom", fill="x")
            body = character.create_rectangle(x, y, x2, y2, fill="orange", outline = "orange", tags="person")
            lava1 = character.create_rectangle(300, 850, 2000, 900, fill="#ff4500", outline = "#ff4500",tags="lava")
            h = character.create_text(200, 50, text=f"Health: {health}", font=("Arial", 75), tags="health")
        if k == 2 and x2 < 0:
            screen = True
            k = 1
            character.move("person", 2000, 0)
            h = character.create_text(200, 50, text=f"Health: {health}", font=("Arial", 75), tags="health")
            block = character.create_rectangle(500, 850, 700, 900, fill="red", outline = "red",tags="block")
            lava1 = character.create_rectangle(701, 850, 2000, 900, fill="#ff4500", outline = "#ff4500",tags="lava")
            block2 = character.create_rectangle(850, 850, 1050, 900, fill="red", outline = "red",tags="block")
            block3 = character.create_rectangle(1150, 825, 1600, 900, fill="red", outline = "red",tags="block")
            block4 = character.create_rectangle(1750, 825, 2000, 900, fill="red", outline = "red",tags="block")
        
    root.after(100, new_screen)    
screen = True    
k = 1
j = 1
d = 0
l = 2
delay_var = tk.BooleanVar(root, value=False)
root.title("The Game")
root.geometry("2000x1200")  
title = tk.Label(root, text="The Parkour Game", bg="#87ceeb", font=("Arial", 100))
root.configure(bg="#87ceeb") 
title.pack(pady=500)
freeze(5000)
clear_screen()
fir = tk.Label(root, text="3", bg="#87ceeb", font=("Arial", 100))
fir.pack(pady=500)
freeze(1000)
clear_screen()
sec = tk.Label(root, text="2", bg="#87ceeb", font=("Arial", 100))
sec.pack(pady=500)
freeze(1000)
clear_screen()
thir = tk.Label(root, text="1", bg="#87ceeb", font=("Arial", 100))
thir.pack(pady=500)
freeze(1000)
clear_screen()
go = tk.Label(root, text="Go", bg="#87ceeb", font=("Arial", 100))
go.pack(pady=500)
freeze(1000)
clear_screen()
ground = tk.Canvas(root, width=2000, height=300, bg="#4caf50", highlightthickness=0)
ground.pack(side="bottom", fill="x")
x = 200
y =  650
x2 = 300
y2 = 900
character = tk.Canvas(root, width=2000, height=900, bg="#87ceeb",highlightthickness=0)
character.pack()
body = character.create_rectangle(x, y, x2, y2, fill="orange", outline = "orange", tags="person")
keys = {"Up": False, "Left": False, "Right": False, 'e': False}
base = 900
block = character.create_rectangle(500, 850, 700, 900, fill="red", outline = "red",tags="block")
lava1 = character.create_rectangle(701, 850, 2000, 900, fill="#ff4500", outline = "#ff4500",tags="lava")
block2 = character.create_rectangle(850, 850, 1050, 900, fill="red", outline = "red",tags="block")
block3 = character.create_rectangle(1150, 825, 1600, 900, fill="red", outline = "red",tags="block")
block4 = character.create_rectangle(1750, 825, 2000, 900, fill="red", outline = "red",tags="block")
game = True
health = 100
enemy_movement = [5, -5]
enemy1 = character.create_rectangle(850, 800, 900, 850, fill="green", outline="green",tags="enemy")
enemy2 = character.create_rectangle(1150, 775, 1200, 825, fill="green", outline="green",tags="enemy2")

h = character.create_text(200, 50, text=f"Health: {health}", font=("Arial", 75), tags="health")
up_counter = 0
root.bind("<KeyPress>", press)
root.bind("<KeyRelease>", release)
move()
gravity()
lava()
enemy()
new_screen()
# character.scale("all", 0, 0, 0.25, 0.25)
# ground.scale("all", 0, 0, 0.25, 0.25)

root.mainloop()



