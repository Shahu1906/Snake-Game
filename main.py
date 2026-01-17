import pygame
import random
pygame.mixer.init()
pygame.init()



pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)

# Sound loading function
def load_sound(thud):
    try:
        return pygame.mixer.Sound(thud)
    except pygame.error as e:
        print(f"Sound error ({thud}): {e}")
        return None
def load_sound(eat):
    try:
        return pygame.mixer.Sound(eat)
    except pygame.error as e:
        print(f"Sound error ({eat}): {e}")
        return None
def load_sound(nagin):
    try:
        return pygame.mixer.Sound(nagin)
    except pygame.error as e:
        print(f"Sound error ({nagin}): {e}")
        return None

# Load all sounds
eat_sound = load_sound('eat.mp3')
game_over_sound = load_sound('thud.mp3')
background_music = load_sound('nagin1.mp3')

# Colors
White = (255, 255, 255)
Red = (255, 0, 0)
Black = (0, 0, 0)
green = (0, 255, 0)
purple = (128,0,128)
voilet = (56.1,0,100)
blue = (0,0,255)
magenta = (255,0,255)
cyan = (0,255,255)
x1 = (153,51,255)

# Screen dimensions
screen_width = 900
screen_height = 600

# Create game window
game_Window = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 55)


#background image
bgimg = pygame.image.load("pygameimagesnake.jpg")
bgimg = pygame.transform.scale(bgimg,(screen_width,screen_height)).convert_alpha()

def Screen_Score(text, color, x, y):
    screen_Text = font.render(text, True, color)
    game_Window.blit(screen_Text, [x, y])

def plot_snake(game_Window, color, snk_list, snake_size):
    for x, y in snk_list:
        pygame.draw.rect(game_Window, color, [x, y, snake_size, snake_size])

def welcome():
    exit_game = False
    while  not exit_game:
        game_Window.fill(White)
        game_Window.blit(bgimg,(0,0))
        Screen_Score("Welcome to snakes game",x1 ,200,40)
        Screen_Score("Press space  bar to play ",magenta,250,550)
        for event in pygame.event.get():
            if event.type == pygame.quit:
                exit_game = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    Game_loop()    

        pygame.display.update()
        clock.tick(60)        

def Game_loop():
    # Game variables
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
    
    # Start background music when game starts
    if background_music:
        background_music.play(-1)
    if background_music:
      background_music.set_volume(0.5) 
    # Initialize hiscore with error handling
    try:
        with open("hiscore.txt", "r") as f:
            hiscore = int(f.read())
    except:
        hiscore = 0

    # Food position
    food_x = random.randint(40, screen_width - 40)
    food_y = random.randint(40, screen_height - 40)
    
    snk_list = []
    snk_length = 1

    while not Exit_Game:
        if Game_Over:
            # Update hiscore if needed
            if score > hiscore:
                hiscore = score
            with open("hiscore.txt", "w") as f:
                f.write(str(hiscore))
            if background_music:
              background_music.stop()
            
            # Game over screen
            game_Window.fill(Black)
            Screen_Score(f"Game Over! Score:{score}", Red, 250, 220)
            Screen_Score("Press enter to continue", Red, 220, 260)
            Screen_Score("Press Esc to Exit", Red, 270, 300)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    Exit_Game = True
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        Game_loop()
                    if event.key == pygame.K_ESCAPE:
                        quit()

        else:
            # Event handling
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    Exit_Game = True

                # Improved direction controls
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RIGHT and velocity_x != -init_velocity:
                        velocity_x = init_velocity
                        velocity_y = 0
                    elif event.key == pygame.K_LEFT and velocity_x != init_velocity:
                        velocity_x = -init_velocity
                        velocity_y = 0
                    elif event.key == pygame.K_DOWN and velocity_y != -init_velocity:
                        velocity_y = init_velocity
                        velocity_x = 0
                    elif event.key == pygame.K_UP and velocity_y != init_velocity:
                        velocity_y = -init_velocity
                        velocity_x = 0

            # Update snake position
            snake_x += velocity_x
            snake_y += velocity_y

            # Wall collision detection - game over condition
            if (snake_x < 0 or snake_x > screen_width - snake_size or 
                snake_y < 0 or snake_y > screen_height - snake_size):
                Game_Over = True
                if game_over_sound:
                 game_over_sound.play()

            # Food collision detection
            if abs(snake_x - food_x) < snake_size and abs(snake_y - food_y) < snake_size:
                score += 10
                food_x = random.randint(40, screen_width - 40)
                food_y = random.randint(40, screen_height - 40)
                snk_length += 5
                if eat_sound :
                    eat_sound.play()

                if score > hiscore:
                    hiscore = score

            # Game rendering
            game_Window.fill(Black)
            Screen_Score(f"Score: {score}  Hiscore: {hiscore}", Red, 5, 5)
            pygame.draw.rect(game_Window, green, [food_x, food_y, snake_size, snake_size])

            # Snake body management
            head = [snake_x, snake_y]
            snk_list.append(head)

            if len(snk_list) > snk_length:
                del snk_list[0]

            # Self collision check
            if head in snk_list[:-1]:
                Game_Over = True
                if game_over_sound:
                 game_over_sound.play()

            plot_snake(game_Window, blue, snk_list, snake_size)
            pygame.display.update()
            clock.tick(fps)

    pygame.quit()
    quit()

# Start the game
welcome()