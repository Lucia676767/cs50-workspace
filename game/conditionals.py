import pgzrun
import random

WIDTH = 800
HEIGHT = 600
SPEED = 8
BALLSPEED = 4
MAX_LIVES = 3

alien = Actor('alien')
ball = Actor('ball')

alien.lives = MAX_LIVES
game_state = "start"
ball.pos = 100, 300
alien.pos = WIDTH / 2, HEIGHT / 2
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
        global game_state
        if alien.colliderect(ball):
            set_alien_hurt()
            reset_positions()
        if game_state == "start":
            if keyboard.space:
                game_state = "playing"
        elif game_state == "playing":
            move_alien()
            move_ball()
            if alien.colliderect(ball):
                set_alien_hurt()
            if alien.colliderect(ball):
                reset_positions()
        elif game_state == "Game_Over":
            screen.fill("pink")
            if keyboard.space:
                reset_game()
                game_state = "playing"

def reset_game():
     alien.lives=MAX_LIVES

def set_alien_hurt():
    alien.image = 'alien_hurt'
    sounds.eep.play()
    clock.schedule_unique(set_alien_normal, 1.0)

def set_alien_normal():
    alien.image = 'alien'

def draw():
    global game_state
    if game_state == "start":
        screen.fill("white")
        screen.draw.text(str("click space to start"), (WIDTH/2, HEIGHT/2), color="black")
    elif game_state == "playing":
        screen.fill("white")
        alien.draw()
        ball.draw()
        screen.draw.text(str(alien.lives), (10,10), color="black")
    elif game_state == "Game_Over":
        print("Game over!")
        screen.fill("pink")
        screen.draw.text(str("Game Over Loser :(\nPress Space to Try Again"), (WIDTH/2, HEIGHT/2), color="black")

def reset_positions():
    global game_state
    print("Alien Lives = " , alien.lives )
    if alien.colliderect(ball) and alien.lives!=0:
        set_alien_hurt()
        ball.x = 0
        ball.y = 0
        alien.lives += -1
    if  alien.lives == 0 :
        game_state = "Game_Over"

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
