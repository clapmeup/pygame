import cv2
import numpy as np
import pygame
import random
#CONSTANCE FOR THE GAME SETUP
WIDTH, HEIGHT=800, 600
PADDLE_WIDTH, PADDLE_HEIGHT=20, 100
PADDLE_SPEED=10
BALL_RADIUS=10
FPS=60
LOWER_GREEN=np.array([35,100,100])
UPPER_GREEN=np.array([85,255,255])
WHITE=(255,255,255)
LINE_COLOUR=(255,255,255)
#INITALIZE PYGAME
pygame.init()
screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("colour controlled ping-pong paddle game")
#LOAD BACKGROUND IMAGE
background=pygame.image.load("pingpong_table.png")
background=pygame.transform.scale(background,(WIDTH,HEIGHT))
#INITALIZE GAME OBJECTS
player_paddle=pygame.Rect(10, HEIGHT//2-PADDLE_HEIGHT//2, PADDLE_WIDTH, PADDLE_HEIGHT)
computer_paddle=pygame.Rect(WIDTH-30,HEIGHT//2-PADDLE_HEIGHT//2, PADDLE_WIDTH, PADDLE_HEIGHT)
ball=pygame.Rect(WIDTH//2, HEIGHT//2, BALL_RADIUS*2, BALL_RADIUS*2)
ball_velocity=[random.choice([5, -5]), random.choice([5, -5])]
score_player,score_computer=0,0
cap=cv2.VideoCapture(0)
def reset_ball():
        ball.center=(WIDTH//2, HEIGHT//2)
        ball_velocity[0]=random.choice([5,-5])
        ball_velocity[1]=random.choice([5,-5])

def move_ball():
        global score_player, score_computer
        ball.x+=ball_velocity[0]
        ball.y+=ball_velocity[1]

        if ball.top<=0 or ball.bottom>=HEIGHT:
                ball_velocity[1]*=-1

        if ball.colliderect(player_paddle) or ball.colliderect(computer_paddle):
                ball_velocity[0]*=-1
        if ball.left<=0:
                score_computer+=1
                reset_ball()
        if ball.right>=WIDTH:
                score_player+=1
                reset_ball()
def detect_color():
        ret,frame=cap.read()
        if not ret:
                return
        frame=cv2.flip(frame,1)
        hsv=cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
        mask=cv2.inRange(hsv,LOWER_GREEN,UPPER_GREEN)
        contours,_=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
        if contours:
                largest_contour=max(contours,key=cv2.contourArea)
                x,y,w,h=cv2.boundingRect(largest_contour)
                player_paddle.y=np.clip(y+h//2-PADDLE_HEIGHT//2,0,HEIGHT-PADDLE_HEIGHT)
def move_computer_paddle():
        if computer_paddle.centery<ball.centery:
                computer_paddle.y+=PADDLE_SPEED
        if computer_paddle.centery>ball.centery:
                computer_paddle.y-=PADDLE_SPEED
        computer_paddle.y=np.clip(computer_paddle.y,0,HEIGHT-PADDLE_HEIGHT)
#GAME LOOP
running=True

clock=pygame.time.Clock()
while running:
        for event in pygame.event.get():
                if event.type==pygame.QUIT:
                        running=False
        detect_color()
        move_ball()
        move_computer_paddle()
        screen.blit(background, (0,0))
        pygame.draw.rect(screen, WHITE, player_paddle)
        pygame.draw.rect(screen, WHITE, computer_paddle)
        pygame.draw.circle(screen, WHITE, ball.center, BALL_RADIUS)
        for i in range(0,HEIGHT,10):
                pygame.draw.line(screen,LINE_COLOUR,(WIDTH//2,i),(WIDTH//2,i+5),2)
        font=pygame.font.Font(None,36)
        score_text=font.render(f"player:{score_player} computer:{score_computer}",True,WHITE)
        screen.blit(score_text,(WIDTH//3,10))
        pygame.display.update()
        clock.tick(FPS)
cap.release()
cv2.destroyAllWindows()
pygame.quit()