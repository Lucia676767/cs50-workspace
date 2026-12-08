import pgzrun

WIDTH = 800
HEIGHT = 600
SPEED = 8
BALLSPEED = 4
alien = Actor('alien')
ball = Actor('ball')

alien.pos = 400, 300
ball.vx=BALLSPEED
ball.vy=BALLSPEED

def move_ball():
    if ball.x > WIDTH:
        alien.x = WIDTH
    if ball.x < 0:
        alien.x = 0
    if ball.y > HEIGHT:
        alien.y = HEIGHT
    if ball.y < 0:
        alien.y = 0
    ball.x += ball.vx
    ball.y += ball.vy


def update():
    move_alien()
    move_ball()

def draw():
    screen.fill("white")
    alien.draw()
    ball.draw()
    screen.draw.text(str(alien.x), (10, 10), color="black")

def move_alien():
    if keyboard.right:
        alien.x += SPEED
    if keyboard.left:
        alien.x -= SPEED
    if keyboard.up:
        alien.y -= SPEED
    if keyboard.down:
        alien.y += SPEED
    if alien.x > WIDTH:
    # then...
        alien.x = WIDTH
    if alien.x < 0:
    # then...
        alien.x = 0
    if alien.y > HEIGHT:
    # then...
        alien.y = HEIGHT
    if alien.y < 0:
    # then...
        alien.y = 0


    # Get started:
    # Add controls so the alien can move in all 4 directions



pgzrun.go()
