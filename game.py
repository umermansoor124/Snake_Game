import pygame
x = pygame.init()
# print(x)

# creating window
windowgame = pygame.display.set_mode((1200, 500))
pygame.display.set_caption("My First Game")

# game specific variable
exist_game = False
game_over = False

# creating a game loop

while not exist_game:
    # pass
    for event in pygame.event.get():
        # print(event)
        if event.type == pygame.QUIT:
            exist_game = True
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT:
                print("You Have Pressed Right Arrow Key")
pygame.quit()
quit()