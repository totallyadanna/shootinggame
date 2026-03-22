import pgzrun

TITLE = "Shooter"
HEIGHT = 400
WIDTH = 500

cannon = Actor("cannon.png")
bullet = Actor("bullet.png")
cannon.x = 250
cannon.y = 440

# creating group of shooters
shooter = []

bullets = []

# giving the column and rows of them
for x in range(4):
    for y in range(3):
        shooter = Actor("shooter.png")
        # determines the layout of the bugs
        shooter.x = 100 + x * 100
        shooter.y = 0 + y * 100
        shooters.append(shooter)


def draw():
    screen.fill("#022957")
    cannon.draw()

    for b in bullets:
        b.draw()

def update():
    if keyboard.left:
        shooter.x = shooter.x - 5

    if keyboard.right:
        shooter.x = shooter.x + 5    




pgzrun.go()

