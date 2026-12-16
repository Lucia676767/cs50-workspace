import pgzrun
import random

WIDTH = 800
HEIGHT = 600
SPEED = 8
BALLSPEED = 4

alien = Actor('alien')
ball = Actor('ball')

alien.lives = 3
state = "start"

alien.pos = 400, 300
ball.vx=BALLSPEED
ball.vy=BALLSPEED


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
        move_alien()
        move_ball()
        if alien.colliderect(ball):
            set_alien_hurt()
        if alien.colliderect(ball):
            reset_positions()
        if state == "start":
                screen.fill("white")
                screen.draw.text(str("click space to start"), (10, 10), color="black")
                if keyboard_space:
                    state == "playing"
                    elif state == "playing":
                        move_alien()
                        move_ball()
                        if alien.colliderect(ball):
                            set_alien_hurt()
                        if alien.colliderect(ball):
                            reset_positions()
                    elif state == "Game_Over":
                            screen.fill("pink")



def set_alien_hurt():
    alien.image = 'alien_hurt'
    sounds.eep.play()
    clock.schedule_unique(set_alien_normal, 1.0)

def set_alien_normal():
    alien.image = 'alien'

def draw():
    if state == "start":
        screen.fill("white")
        screen.draw.text(str("click space to start"), (10, 10), color="black")
        if keyboard_space:
            state == "playing"
            elif state == "playing":
                    screen.fill("white")
                    alien.draw()
                    ball.draw()
                    screen.draw.text(str(alien.lives), (10, 10), color="black")
            elif state == "Game_Over":
                    screen.fill("pink")


def reset_positions():
    global state
    move_alien()
    move_ball()
    if alien.colliderect(ball):
        set_alien_hurt()
    if alien.colliderect(ball):
        ball.x = 0
        ball.y = 0
        alien.lives += -1
    if  alien.lives == 0 :
        state = "Game_Over"
        move_ball()
        print("Game over!")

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
        alien.x = WIDTH
    if alien.x < 0:
        alien.x = 0
    if alien.y > HEIGHT:
        alien.y = HEIGHT
    if alien.y < 0:
        alien.y = 0


pgzrun.go()
