import pygame
import random
pygame.init()
screen=pygame.display.set_mode((1000,800))
pygame.display.set_caption("Snake Game ")
#snake position
x=300
y=200

#snake size
size=20
#speed
speed=20
#Movement direction
dx=0
dy=0
#Food position
food_x=random.randrange(0,1000,20)
food_y=random.randrange(0,800,20)

score=0

font=pygame.font.SysFont(None,30)

#Snake Body
snake_body=[]
snake_length=1

clock=pygame.time.Clock()
#Game loop
running=True
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        #Keyboard events
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_UP:
                dx=0
                dy=-speed
            elif event.key==pygame.K_DOWN:
                dx=0
                dy=speed
            elif event.key==pygame.K_LEFT:
                dx=-speed
                dy=0
            elif event.key==pygame.K_RIGHT:
                dx=speed
                dy=0
    #Update position
    x+=dx
    y+=dy
    #wall collision
    if x<0 or x>1000-size or y<0 or y>800-size:
        running=False
    #Update Snake Body
    head=[x,y]
    snake_body.append(head)
    if len(snake_body)>snake_length:
        snake_body.pop(0)
    #self collision
    for part in snake_body[:-1]:
        if x==part[0] and y==part[1]:
            running=False
    #Food collision
    if(x<food_x+20 and x+size>food_x and y<food_y+20 and y+size>food_y):
        score+=1
        snake_length+=1
        while True:
            food_x=random.randrange(0,1000,20)
            food_y=random.randrange(0,800,20)

            if [food_x,food_y] not in snake_body:
                break
        

    #Background
    screen.fill((0,0,0))#Black
    #Display Score
    text=font.render("Score: "+str(score),True,(255,255,255))
    screen.blit(text,(10,10))

    #Draw Snake
    for part in snake_body:
        pygame.draw.rect(screen,(0,255,0),(part[0],part[1],size,size))
    #Draw Food
    pygame.draw.rect(screen,(255,0,0),(food_x,food_y,20,20))
    #Update screen
    pygame.display.update()
    clock.tick(5)
#Game Over screen
screen.fill((0,0,0))
game_over_font=pygame.font.SysFont(None,60)
game_text=game_over_font.render("GAME OVER",True,(255,0,0))
screen.blit(game_text,(350,350))
score_text=font.render("Final Score:"+str(score),True,(255,255,255))
screen.blit(score_text,(400,450))
pygame.display.update()
pygame.time.wait(5000)
pygame.quit()
