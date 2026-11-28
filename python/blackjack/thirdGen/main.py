import time
import pygame
import random

# Misc
pygame.init()

# Game functions
standardDeck = {}
def cardCreate(imageLocation,value):
    global standardDeck
    imageID = f"./cardPNG's/{imageLocation}.png"
    image = pygame.image.load(imageID)
    standardDeck.update({image:value})
    return (image,value)

# Start of program console output
while True:
    name = input("Enter the user's name: ")
    if len(name) < 1:
        print("Please enter a name")
    else:
        name = name.strip().title()
        break
print("\n===== KEYBINDS =====\n[BACKSPACE] - Kill program\n[LEFT_ARROW] - Decrement bet by 100\n[DOWN_ARROW] - Decrement bet by 10\n[RIGHT_ARROW] - Increment bet by 100\n[UP_ARROW] - Increment bet by 10\n1 - Show the first two cards\n3 - Show the third card\n4 - Show the fourth card\n5 - Show the fifth card\n[ENTER] - Stand and campare hand with the dealer\no - Choose ace to equal 1\ne - Choose ace to equal 11")
time.sleep(5)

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
clubs_A = cardCreate("clubs_A",1)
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
diamonds_A = cardCreate("diamonds_A",1)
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
hearts_A = cardCreate("hearts_A",1)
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
spades_A = cardCreate("spades_A",1)

# Screen creator
screen = pygame.display.set_mode((1380,1000))
clock = pygame.time.Clock()

# Textharley
textSettings = pygame.font.Font(None, 50)
chips = 1000
bet = 0



#===========================
# START OF GAME LOOP
#===========================

# New deck
deck = list(standardDeck.keys())
random.shuffle(deck)

# Player cards
playerCoords = ((35,630),(302,630),(569,630),(836,630),(1103,630))
playerCards = [blank,blank,blank,blank,blank]

# Dealer cards
dealerCoords = ((35,35),(302,35),(569,35),(836,35),(1103,35))
dealerCards = [blank,blank,blank,blank,blank]

running = True
freezeBet = False
stopMovement = False
allowComparison = False
while running:
    for event in pygame.event.get():
        if event == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE:
                running = False
            
            if event.key == pygame.K_1:
                freezeBet = True
                allowComparison = True
                playerCards[0] , playerCards[1] = [deck[0],standardDeck[deck[0]]] , [deck[1],standardDeck[deck[1]]]
                if standardDeck[playerCards[0][0]] == 1 or standardDeck[playerCards[0][0]] == 11:
                    stopMovement = True
                    if event.key == pygame.K_e:
                        standardDeck[playerCards[0]] = 11
                    elif event.key == pygame.K_o:
                        standardDeck[playerCards[0]] = 1
                stopMovement = False
                if standardDeck[playerCards[1][0]] == 1 or standardDeck[playerCards[1][0]] == 11:
                    stopMovement = True
                    if event.key == pygame.K_e:
                        standardDeck[playerCards[1]] = 11
                    elif event.key == pygame.K_o:
                        standardDeck[playerCards[1]] = 1
                stopMovement = False
                if standardDeck[deck[-1]] == 10 or standardDeck[deck[-1]] == 11 or standardDeck[deck[-1]] == 1: # Dealer
                    dealerCards[0] = [deck[-2] , standardDeck[deck[-2]]]
                else:
                    dealerCards[0] = [deck[-1],standardDeck[deck[-1]]]
            
            if not freezeBet:
                if event.key == pygame.K_UP or event.key == pygame.K_w:
                    if (chips - 100) < 0:
                        bet += chips
                        chips = 0
                    else:
                        bet += 100
                        chips -= 100
                elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                    if chips - 10 < 0:
                        bet += chips
                        chips = 0
                    else:
                        bet += 10
                        chips -= 10 
                elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                    if bet - 100 < 0:
                        chips += bet
                        bet = 0
                    else:
                        bet -= 100
                        chips += 100
                elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                    if bet - 10 < 0:
                        chips += bet
                        bet = 0
                    else: 
                        chips += 10
                        bet -= 10

    # Screen constants
    screen.fill(BG_YELLOW)
    pygame.draw.polygon(screen,BG_GREEN,((10,10),(10,990),(1370,990),(1370,10)))
    displayChips = textSettings.render(f"{name}'s chips: {chips}",True,WHITE)
    displayBet = textSettings.render(f"Bet: {bet}",True,WHITE)
    #   Player card display
    screen.blit(playerCards[0][0],playerCoords[0])
    screen.blit(playerCards[1][0],playerCoords[1])
    screen.blit(playerCards[2][0],playerCoords[2])
    screen.blit(playerCards[3][0],playerCoords[3])
    screen.blit(playerCards[4][0],playerCoords[4])
    screen.blit(displayChips,(60,550))
    screen.blit(displayBet,(60,590))
    #   Dealer card display
    screen.blit(dealerCards[0][0],dealerCoords[0])
    screen.blit(dealerCards[1][0],dealerCoords[1])
    screen.blit(dealerCards[2][0],dealerCoords[2])
    screen.blit(dealerCards[3][0],dealerCoords[3])
    screen.blit(dealerCards[4][0],dealerCoords[4])
    screen.blit(textSettings.render("Dealer",True,WHITE),(60,390))

    # Finalise frame
    pygame.display.set_caption("Harley's Blackjack v3.0 (In dev)")
    pygame.display.flip()
    clock.tick(50)
pygame.quit()
