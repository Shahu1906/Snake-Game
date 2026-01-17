import pygame
pygame.init()
import random 

# Colors
White =(255,255,255)
Red =(255,0,0)
Black= (0,0,0)

screen_width = 900
screen_height = 600

#creating Window
game_Window = pygame.display.set_mode((screen_width,screen_height))

# Game title
pygame.display.set_caption("Snake Game")
pygame.display.update()

clock = pygame.time.Clock()
font = pygame.font.SysFont(None,55)


def Screen_Score(text,color,x,y):
     screen_Text = font.render(text,True,color)
     game_Window.blit(screen_Text,[x,y])

def plot_snake(game_Window,color,snk_list,snake_size):
    for x,y in snk_list:
      pygame.draw.rect(game_Window,color,[x,y,snake_size,snake_size])




def Game_loop():
    #Game specific vairables 
    Exit_Game = False
    Game_Over = False
    snake_x = 45
    snake_y = 55
    velocity_x = 0
    velocity_y = 0
    snake_size = 20
    init_velocity = 4
    fps = 60
    score = 0
    food_x = random.randrange(40,screen_width//2)
    food_y = random.randrange(40,screen_height//2)
    snk_list = []
    snk_length = 1
    with open("hiscore.txt","r") as f :
     hiscore = f.read()

    while not Exit_Game:
        if Game_Over:
            with open("hiscore.txt","w") as f:
                f.write(str(hiscore))
            game_Window.fill(White)
            Screen_Score("Game Over! Press Enter To Continue",Red,100 ,250)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    Exit_Game = True
                
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        Game_loop()

        else :    
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    Exit_Game = True
            
            
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RIGHT:
                        velocity_x = init_velocity
                        velocity_y= 0

                    if event.key == pygame.K_LEFT:
                        velocity_x = -init_velocity
                        velocity_y = 0

                    if event.key == pygame.K_DOWN:
                        velocity_y =  init_velocity
                        velocity_x =0

                    if event.key == pygame.K_UP:
                        velocity_y = -init_velocity
                        velocity_x = 0

            snake_x = snake_x +velocity_x
            snake_y = snake_y +velocity_y
        
            if abs(snake_x-food_x)<10 and abs(snake_y- food_y)<10:
                score+=10
                food_x = random.randrange(40,screen_width//2)
                food_y = random.randrange(40,screen_height//2)
                snk_length+=5
                if score > hiscore:
                    hiscore = score
                
            game_Window.fill(White)
            Screen_Score("Score: "+str(score)+"  Hiscore : "+str(hiscore),Red,5,5)
            pygame.draw.rect(game_Window,Red,[food_x,food_y,snake_size,snake_size])

            head = []
            head.append(snake_x)
            head.append(snake_y)
            snk_list.append(head)

            if len(snk_list)>snk_length:
                del snk_list[0]

            if head in snk_list[:-1]:
                Game_Over = True

            if snake_x<0 or snake_x>screen_width or snake_y<0 or snake_y>screen_height:
                Game_Over =  True
                print("Game over")

            plot_snake(game_Window,Black,snk_list,snake_size)
        pygame.display.update()
        clock.tick(fps)

    pygame.quit()
    quit()

Game_loop()