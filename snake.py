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
food_position_x=random.randint(0,580)
food_position_y=random.randint(0,580)
food=pygame.Rect(food_position_x,food_position_y,20,20)

#snake
snake=pygame.Rect(290,290,20,20)
snake_speed_x=3
snake_speed_y=0

#tail
tail=pygame.Rect(290,290,20,20)
tail_count1=0
tail_count2=0

snake_body=[snake]

#text
lose_text=font.render("You lost, press R to restart",True, white)

#game over
game_over_state = False

snakes_locations_x=[]
snakes_locations_y=[]


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys=pygame.key.get_pressed()

    screen.fill((20,20,20))

    #draw
    pygame.draw.rect(screen,green,snake)
    pygame.draw.rect(screen,red,food)

    
    if tail_count1<tail_count2:
        tail_count1+=1
        snake_body.append(tail)
        print(snake_body)


    #snake movement
    snake.x += snake_speed_x
    snake.y += snake_speed_y
    
    snakes_locations_x.append(snake.x)
    snakes_locations_y.append(snake.y)

    if len(snakes_locations_x)>=13:
        snakes_locations_x.pop(0)
    if len(snakes_locations_y)>=13:
            snakes_locations_y.pop(0)

    old_location_x=snakes_locations_x[0]
    old_location_y=snakes_locations_y[0]

    tail=pygame.Rect(old_location_x,old_location_y,20,20)
    pygame.draw.rect(screen,green,tail)

    #movement keys
    if keys[pygame.K_UP]:
        snake_speed_y = -3
        snake_speed_x = 0
    if keys[pygame.K_DOWN]:
        snake_speed_y = 3
        snake_speed_x = 0
    if keys[pygame.K_LEFT]:
        snake_speed_y = 0
        snake_speed_x = -3
    if keys[pygame.K_RIGHT]:
        snake_speed_y = 0
        snake_speed_x = 3
    if keys[pygame.K_w]:
        snake_speed_y = -3
        snake_speed_x = 0
    if keys[pygame.K_s]:
        snake_speed_y = 3
        snake_speed_x = 0
    if keys[pygame.K_a]:
        snake_speed_y = 0
        snake_speed_x = -3
    if keys[pygame.K_d]:
        snake_speed_y = 0
        snake_speed_x = 3
        

    #food spawn
    if snake.colliderect(food):
        tail_count2+=1
        new_food_position_x=random.randint(0,580)
        new_food_position_y=random.randint(0,580)
        food=pygame.Rect(new_food_position_x,new_food_position_y,20,20)


    #checking game over
    if snake.x < 0:
        game_over_state=True
    if snake.x > 580:
        game_over_state=True
    if snake.y < 0:
        game_over_state=True
    if snake.y > 580:
        game_over_state=True

    if game_over_state:
        snake_speed_x=0
        snake_speed_y=0
        screen.blit(lose_text, (90,150))    
        if keys[pygame.K_r]:
            game_over_state=False
            snake.x=290
            snake.y=290
            new_food_position_x=random.randint(0,580)
            new_food_position_y=random.randint(0,580)
            food=pygame.Rect(new_food_position_x,new_food_position_y,20,20)   

    pygame.display.flip()

    clock.tick(60) 

pygame.quit()