import time
import pygame
import random

# Misc
pygame.init()

# Game functions
def cardCreate(imageLocation,value,standardDeck = []):
    imageID = f"./cardPNG's/{imageLocation}.png"
    image = pygame.image.load(imageID)
    return (image,value)

# Start of program console output
while True:
    name = input("Enter the user's name: ")
    if len(name) < 1:
        print("Please enter a name")
    else:
        name = name.strip().title()
        break
print("\n[BACKSPACE] - Kill program\n[LEFT_ARROW] - Decrement bet by 100\n[DOWN_ARROW] - Decrement bet by 10\n[RIGHT_ARROW] - Increment bet by 100\n[UP_ARROW] - Increment bet by 10\n1 - Show the first two cards\n3 - Show the third card\n4 - Show the fourth card\n5 - Show the fifth card\n[ENTER] - Stand and campare hand with the dealer")

# Colours
WHITE = (255,255,255)
RED = (255,0,0)
GREEN = (0,255,0)
BLUE = (0,0,255)
BG_GREEN = (50,160,75)
BG_YELLOW = (200,200,50)

# Card identification
blank = (pygame.image.load(f"./cardPNG's/blank.png"),0)
clubs_2 = cardCreate("clubs_2", 2)
clubs_3 = cardCreate("clubs_3", 3)
clubs_4 = cardCreate("clubs_4", 4)
clubs_5 = cardCreate("clubs_5", 5)
clubs_6 = cardCreate("clubs_6", 6)
clubs_7 = cardCreate("clubs_7", 7)
clubs_8 = cardCreate("clubs_8", 8)
clubs_9 = cardCreate("clubs_9", 9)
clubs_10 = cardCreate("clubs_10", 10)
clubs_J = cardCreate("clubs_J", 10)
clubs_Q = cardCreate("clubs_Q", 10)
clubs_K = cardCreate("clubs_K", 10)
clubs_A = [f"./cardPNG's/clubs_A.png", 1]
diamonds_2 = cardCreate("diamonds_2", 2)
diamonds_3 = cardCreate("diamonds_3", 3)
diamonds_4 = cardCreate("diamonds_4", 4)
diamonds_5 = cardCreate("diamonds_5", 5)
diamonds_6 = cardCreate("diamonds_6", 6)
diamonds_7 = cardCreate("diamonds_7", 7)
diamonds_8 = cardCreate("diamonds_8", 8)
diamonds_9 = cardCreate("diamonds_9", 9)
diamonds_10 = cardCreate("diamonds_10", 10)
diamonds_J = cardCreate("diamonds_J", 10)
diamonds_Q = cardCreate("diamonds_Q", 10)
diamonds_K = cardCreate("diamonds_K", 10)
diamonds_A = [f"./cardPNG's/diamonds_A.png", 1]
hearts_2 = cardCreate("hearts_2", 2)
hearts_3 = cardCreate("hearts_3", 3)
hearts_4 = cardCreate("hearts_4", 4)
hearts_5 = cardCreate("hearts_5", 5)
hearts_6 = cardCreate("hearts_6", 6)
hearts_7 = cardCreate("hearts_7", 7)
hearts_8 = cardCreate("hearts_8", 8)
hearts_9 = cardCreate("hearts_9", 9)
hearts_10 = cardCreate("hearts_10", 10)
hearts_J = cardCreate("hearts_J", 10)
hearts_Q = cardCreate("hearts_Q", 10)
hearts_K = cardCreate("hearts_K", 10)
hearts_A = [f"./cardPNG's/hearts_A.png", 1]
spades_2 = cardCreate("spades_2", 2)
spades_3 = cardCreate("spades_3", 3)
spades_4 = cardCreate("spades_4", 4)
spades_5 = cardCreate("spades_5", 5)
spades_6 = cardCreate("spades_6", 6)
spades_7 = cardCreate("spades_7", 7)
spades_8 = cardCreate("spades_8", 8)
spades_9 = cardCreate("spades_9", 9)
spades_10 = cardCreate("spades_10", 10)
spades_J = cardCreate("spades_J", 10)
spades_Q = cardCreate("spades_Q", 10)
spades_K = cardCreate("spades_K", 10)
spades_A = [f"./cardPNG's/spades_A.png", 1]

# Screen creator
screen = pygame.display.set_mode((1380,1000))
clock = pygame.time.Clock()

# Textharley
textSettings = pygame.font.Font(None, 50)
chips = 1000
displayChips = textSettings.render(f"{name}'s chips: {chips}",True,WHITE)

# Player cards
playerCoords = ((35,630),(302,630),(569,630),(836,630),(1103,630))
playerCards = [blank[0],blank[0],blank[0],blank[0],blank[0]]

time.sleep(1)
running = True
while running:
    for event in pygame.event.get():
        if event == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE:
                running = False

    

    # Screen constants
    screen.fill(BG_YELLOW)
    pygame.draw.polygon(screen,BG_GREEN,((10,10),(10,990),(1370,990),(1370,10)))
    #   Player card display
    screen.blit(playerCards[0],playerCoords[0])
    screen.blit(playerCards[1],playerCoords[1])
    screen.blit(playerCards[2],playerCoords[2])
    screen.blit(playerCards[3],playerCoords[3])
    screen.blit(playerCards[4],playerCoords[4])
    screen.blit(displayChips,(65,600))

    # Finalise frame
    pygame.display.set_caption("Harley's Blackjack v3.0")
    pygame.display.flip()
    clock.tick(50)
pygame.quit()
