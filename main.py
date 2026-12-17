import pygame
import random

pygame.init()
screen=pygame.display.set_mode((800,600))
clock=pygame.time.Clock()

pygame.display.set_caption('Snake Game')
font = pygame.font.Font(None,36)

#food
def food():
    while True:
        x=random.randint(0,39)
        y=random.randint(0,29)

        food_position = (x*CELL_SIZE,y*CELL_SIZE)

        if food_position not in snake_body:
            return x,y
        
def reset_game():
    global x,y,score,direction,snake_body,food_x,food_y,CELL_SIZE
    x=100
    y=100
    score=0
    direction=(20,0)
    snake_body = [(100, 100), (80, 100), (60, 100)]

    food_x,food_y = food()

def show():
    print('GAME OVER')
    print('SCORE=',score)

CELL_SIZE=20

reset_game()

#game loop
running=True
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False

    screen.fill((0,0,0))

    #Food block
    pygame.draw.rect(screen,(255,0,0),(food_x*CELL_SIZE,food_y*CELL_SIZE,CELL_SIZE,CELL_SIZE))

    #Snake's Head
    pygame.draw.rect(screen,(0,225,0),(snake_body[0][0],snake_body[0][1],CELL_SIZE,CELL_SIZE))

    #Snake's body
    for segment in snake_body[1:]:
        pygame.draw.rect(screen,(0,0,255),(segment[0],segment[1],CELL_SIZE,CELL_SIZE))

    #score block
    score_text = font.render(f'Score: {score}',True,(255,255,255))
    screen.blit(score_text,(10,10))

    pygame.display.update()
    clock.tick(20)

    #snake moves
    x+=direction[0]
    y+=direction[1]   

    #wall hit
    if 0 > x or x >= 800 or 0 > y or y >= 600:
        # running = False 
        show()
        reset_game()
        continue


    
    #movement
    keys=pygame.key.get_pressed()
    
    if keys[pygame.K_UP] and direction != (0,20):
        direction = (0,-20)

    elif keys[pygame.K_DOWN] and direction != (0,-20):
        direction = (0,20)

    elif keys[pygame.K_LEFT] and direction != (20,0):
        direction = (-20,0)

    elif keys[pygame.K_RIGHT] and direction != (-20,0):
        direction = (20,0) 
    
    snake_grid_x = x // CELL_SIZE
    snake_grid_y = y // CELL_SIZE
    
    #food collision
    grow=False
    if snake_grid_x == food_x and snake_grid_y == food_y:
        grow=True
        food_x,food_y = food()
        score+=1
    
    snake_body.insert(0,(x,y))

    #snake bite its own body
    if snake_body[0] in snake_body[1:]:
        # running = False
        show()
        reset_game()
        continue

    if not grow:
        snake_body.pop()
pygame.quit()

