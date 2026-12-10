import pygame
import random

pygame.init()

font=pygame.font.Font(None, 50)

screen = pygame.display.set_mode((600,600))

clock = pygame.time.Clock()

#colors
white=(250,250,250)
green=(50,150,50)
red=(250,50,50)

#food
food_position_x=random.randint(0,29)*20
food_position_y=random.randint(0,29)*20
food=pygame.Rect(food_position_x,food_position_y,20,20)

#snake
snake=pygame.Rect(280,280,20,20)
snake_speed_x=0
snake_speed_y=0
direction=""
snakes_locations_x=[]
snakes_locations_y=[]

#tail
tail=pygame.Rect(20,20,20,20)
tail_count=0

#text
lose_text=font.render("You lost, press R to restart",True, white)
win_text=font.render("You won, press R to restart",True, white)

#game over
game_over_state = False

#time
new_time=pygame.time.get_ticks()


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys=pygame.key.get_pressed()

    screen.fill((20,20,20))

    #draw
    for x in range(0, 600, 20):
        pygame.draw.line(screen, (45, 45, 45), (x, 0), (x, 600))

    for y in range(0, 600, 20):
        pygame.draw.line(screen, (45, 45, 45), (0, y), (600, y))

    pygame.draw.rect(screen,green,snake)
    pygame.draw.rect(screen,red,food)

    #snake movement
    current_time=pygame.time.get_ticks()
    if current_time - new_time>=100:
        snake.x += snake_speed_x
        snake.y += snake_speed_y
        snakes_locations_x.append(snake.x)
        snakes_locations_y.append(snake.y)
        new_time=current_time

    #Tail movement and draw
    limit = 2*tail_count + 1
    if tail_count >= 1:
        for t in range(tail_count):
            index = len(snakes_locations_x) - 2-t

            if index >= 0:
                old_location_x = snakes_locations_x[index]
                old_location_y = snakes_locations_y[index]

                tail = pygame.Rect(old_location_x, old_location_y, 20, 20)
                pygame.draw.rect(screen, green, tail)

                if food.colliderect(tail):
                    food_is_clear=False

                if t > 0 and snake.colliderect(tail):
                  game_over_state = True

    #Remove old positions
    while len(snakes_locations_x) > limit:
        snakes_locations_x.pop(0)
        snakes_locations_y.pop(0)

    #movement keys
    if keys[pygame.K_UP] and direction!="down":
        snake_speed_y = -20
        snake_speed_x = 0
        direction="up"
    if keys[pygame.K_DOWN] and direction!="up":
        snake_speed_y = 20
        snake_speed_x = 0
        direction="down"
    if keys[pygame.K_LEFT] and direction!="right":
        snake_speed_y = 0
        snake_speed_x = -20
        direction="left"
    if keys[pygame.K_RIGHT] and direction!="left":
        snake_speed_y = 0
        snake_speed_x = 20
        direction="right"
    if keys[pygame.K_w] and direction!="down":
        snake_speed_y = -20
        snake_speed_x = 0
        direction="up"
    if keys[pygame.K_s] and direction!="up":
        snake_speed_y = 20
        snake_speed_x = 0
        direction="down"
    if keys[pygame.K_a] and direction!="right":
        snake_speed_y = 0
        snake_speed_x = -20
        direction="left"
    if keys[pygame.K_d] and direction!="left":
        snake_speed_y = 0
        snake_speed_x = 20
        direction="right"
    
    #food spawn
    food_is_clear=True
    if snake.colliderect(food):
        tail_count+=1
        while True:
            new_food_position_x=random.randint(0,29)*20
            new_food_position_y=random.randint(0,29)*20

            food=pygame.Rect(new_food_position_x,new_food_position_y,20,20)
            if food_is_clear and not food.colliderect(snake):
                break


    #checking game over
    if snake.x < 0:
        game_over_state=True
    if snake.x > 580:
        game_over_state=True
    if snake.y < 0:
        game_over_state=True
    if snake.y > 580:
        game_over_state=True
    if tail_count>=20:
        game_over_state=True
    
    #Game over and restart
    if game_over_state:
        snake_speed_x=0
        snake_speed_y=0
        snakes_locations_x.clear()
        snakes_locations_y.clear()
        direction=""
        if tail_count<20:
            screen.blit(lose_text, (90,150))   
        else:
            screen.blit(win_text, (90,150))  

        if keys[pygame.K_r]:
            game_over_state=False
            snake.x=280
            snake.y=280
            tail_count=0
            new_food_position_x=random.randint(0,29)*20
            new_food_position_y=random.randint(0,29)*20
            food=pygame.Rect(new_food_position_x,new_food_position_y,20,20)   

    pygame.display.flip()

    clock.tick(60) 

pygame.quit()