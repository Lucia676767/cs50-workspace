import pgzrun
import random

WIDTH = 800
HEIGHT = 600
SPEED = 8
BALLSPEED = 4

alien = Actor('alien')
ball = Actor('ball')
alien.lives = 3
state = "playing"



alien.pos = 400, 300
ball.vx=BALLSPEED
ball.vy=BALLSPEED


def reset_positions():
    move_alien()
    move_ball()
    if alien.colliderect(ball):
        set_alien_hurt()
    if alien.colliderect(ball):
        ball.x = 0
        ball.y = 0
        alien.lives += -1
    if  alien.lives == 0 :
        ballm()
        print("Game over!")




def move_ball():
    if ball.x > WIDTH:
        ball.vx = -BALLSPEED - random.randint(3, 8)
    if ball.x < 0:
        ball.vx = BALLSPEED
    if ball.y > HEIGHT:
        ball.vy = -BALLSPEED - random.randint(3, 8)
    if ball.y < 0:
        ball.vy = BALLSPEED
    ball.x += ball.vx
    ball.y += ball.vy


def update():
    if alien.lives>0:
        move_alien()
        move_ball()
        if alien.colliderect(ball):
            set_alien_hurt()
        if alien.colliderect(ball):
            reset_positions()




def set_alien_hurt():
    alien.image = 'alien_hurt'
    sounds.eep.play()
    clock.schedule_unique(set_alien_normal, 1.0)

def set_alien_normal():
    alien.image = 'alien'


def draw():
    screen.fill("white")
    alien.draw()
    ball.draw()
    screen.draw.text(str(alien.lives), (10, 10), color="black")
    if alien.colliderect(ball):
        lives = -1
        reset_positions()
        state = "stop"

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
