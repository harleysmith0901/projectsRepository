import pygame , time , random

#========== Terminal Output ==========
print("")
while True: # Name validation
    name = (input("Enter the user's name: ").strip().title()) + "'s          Chips: "
    if name == "'s          Chips: ":
        print("Please enter a name")
        continue
    break
print("\n========== KeyBinds ==========\n[BACKSPACE]   | Exit window\n[LEFT_SHIFT]  | Go all out (decrease bet to 0)\n[RIGHT_SHIFT] | Go all in (increase bet to its max)\n[UP_ARROW]    | Increase bet by 100\n[RIGHT_ARROW] | Increase bet by 10\n[DOWN_ARROW]  | Decrease bet by 100\n[LEFT_ARROW]  | Decrease bet by 10\n[ENTER]       | Stand and compare cards with the dealer\n1             | Play the first two cards / confirm bet\n3             | Play the third card\n4             | Play the fourth card\n5             | Play the fith card\ne             | Choose the new ace to be 11 (if applicable)\no             | Choose the new ace to be 1 (if applicable)")
time.sleep(5)

#========== Window Creation ==========
pygame.init()

#========== Variable Initialisations (Only once) ==========
chips = 1000
bet = 0

#========== Main Program ==========
def Main():
    #========== Global Values ==========
    global chips , bet , name , deckDict , deck , playerHand , freezeMovement , dealerHand , event , cardsCounter , resultStatus , textSettings , running , roundOver , PLAYER_COORDS , DEALER_COORDS , deckIndex

    #========== Functions ==========
    def handValue(who):
        global playerHand
        global dealerHand
        total = 0
        for i in range(5):
            if who == "player":
                total += playerHand[i][1]
            if who == "dealer":
                total += dealerHand[i][1]
        return total

    def givePlayerCard(index):
        global freezeMovement , playerHand , deck , deckDict , event , cardsCounter , PLAYER_COORDS , deckIndex
        playerHand[index] = [deck[deckIndex] , deckDict[deck[deckIndex]]]
        deckIndex += 1
        showCards()
        pygame.display.flip()
        if playerHand[index][1] == 1:
            if handValue("player") + 10 == 21:
                playerHand[index][1] = 11
            elif handValue("player") + 10 > 21:
                playerHand[index][1] = 1
            elif handValue("player") + 10 < 21:
                freezeMovement = True
                pendingAce = True
                showCards()
                while pendingAce:
                    for aceEvent in pygame.event.get():
                        if aceEvent.type == pygame.KEYDOWN:
                            if aceEvent.key == pygame.K_e:
                                playerHand[index][1] = 11
                                deckDict[playerHand[index][0]] = 11
                                freezeMovement = False
                                pendingAce = False
                            elif aceEvent.key == pygame.K_o:
                                playerHand[index][1] = 1
                                deckDict[playerHand[index][0]] = 1
                                freezeMovement = False
                                pendingAce = False
                            elif aceEvent.key == pygame.K_BACKSPACE:
                                chips = 0
                                bet = 0
                                running = False
                                return
        cardsCounter = index + 1
        pygame.display.flip()
        checkStatus()

    def handLength(who):
        global dealerHand , playerHand
        if who == "player":
            array = playerHand.copy()
        elif who == "dealer":
            array = dealerHand.copy()
        length = 0
        for i in range(5):
            if not array[i][1] == 0:
                length += 1
        return length

    def checkStatus():
        if handValue("player") > 21:
            endgame("loss")
        elif handValue("player") == 21:
            checkAgainstDealer()
        if handLength("player") == 5:
            checkAgainstDealer()

    def addDealer():
        global dealerHand , playerHand , deckDict , deck , freezeMovement , deckIndex
        freezeMovement = True
        slot = handLength("dealer")
        while handValue("dealer") < 17 and slot < 5 and deckIndex < len(deck) - 2:
            dealerHand[slot] = [deck[deckIndex] , deckDict[deck[deckIndex]]]
            if dealerHand[slot][1] == 1:
                if handValue("dealer") + 10 >= 17 and handValue("dealer") + 10 <= 21:
                    dealerHand[slot][1] = 11
            slot += 1
            deckIndex += 1
            showCards()

    def checkAgainstDealer():
        addDealer()
        pygame.display.flip()
        if handValue("player") <= 21 and handValue("dealer") > 21:
            endgame("win")
        elif handValue("player") < handValue("dealer"):
            endgame("loss")
        elif handValue("player") > handValue("dealer"):
            endgame("win")
        elif handValue("player") == handValue("dealer"):
            endgame("tie")

    def endgame(status):
        global freezeMovement , resultStatus , chips , bet , textSettings , running , roundOver
        freezeMovement = True
        if status == "loss":
            resultStatus = "Loss"
        elif status == "tie":
            resultStatus = "Draw"
            chips += bet
        elif status == "win":
            resultStatus = "Win"
            chips += bet * 2
        pygame.draw.polygon(screen,L_BLUE,((569,525),(569,475),(811,475),(811,525)))
        if resultStatus == "Loss":
            textSurface = textSettings.render(resultStatus,True,WHITE)
            screen.blit(textSurface,textSurface.get_rect(center=(690 , 500)))
        if resultStatus == "Draw":
            textSurface = textSettings.render(resultStatus,True,WHITE)
            screen.blit(textSurface,textSurface.get_rect(center=(690 , 500)))
        if resultStatus == "Win":
            textSurface = textSettings.render(resultStatus,True,WHITE)
            screen.blit(textSurface,textSurface.get_rect(center=(690 , 500)))
        pygame.display.flip()
        time.sleep(3)
        roundOver = True
        bet = 0

    def showCards():
        global playerHand , PLAYER_COORDS , dealerHand , DEALER_COORDS
        for i in range(5):
            screen.blit(playerHand[i][0],PLAYER_COORDS[i])
            screen.blit(dealerHand[i][0],DEALER_COORDS[i])
        pygame.display.flip()

    #========== Screen Creator ==========
    screen = pygame.display.set_mode((1380,1000))
    clock = pygame.time.Clock()

    #========== Card Initialisations ==========
    deckDict = {pygame.image.load("./cardPNG's/blank.png"):0}
    def createCard(imageID,value):
        global deckDict
        imageID = pygame.image.load(f"./cardPNG's/{imageID}.png")
        deckDict.update({imageID:value})
        return [imageID,value]
    blank = [pygame.image.load("./cardPNG's/blank.png"),0]
    clubs_A = createCard("clubs_A",1)
    clubs_2 = createCard("clubs_2",2)
    clubs_3 = createCard("clubs_3",3)
    clubs_4 = createCard("clubs_4",4)
    clubs_5 = createCard("clubs_5",5)
    clubs_6 = createCard("clubs_6",6)
    clubs_7 = createCard("clubs_7",7)
    clubs_8 = createCard("clubs_8",8)
    clubs_9 = createCard("clubs_9",9)
    clubs_10 = createCard("clubs_10",10)
    clubs_J = createCard("clubs_J",10)
    clubs_Q = createCard("clubs_Q",10)
    clubs_K = createCard("clubs_K",10)
    diamonds_A = createCard("diamonds_A",1)
    diamonds_2 = createCard("diamonds_2",2)
    diamonds_3 = createCard("diamonds_3",3)
    diamonds_4 = createCard("diamonds_4",4)
    diamonds_5 = createCard("diamonds_5",5)
    diamonds_6 = createCard("diamonds_6",6)
    diamonds_7 = createCard("diamonds_7",7)
    diamonds_8 = createCard("diamonds_8",8)
    diamonds_9 = createCard("diamonds_9",9)
    diamonds_10 = createCard("diamonds_10",10)
    diamonds_J = createCard("diamonds_J",10)
    diamonds_Q = createCard("diamonds_Q",10)
    diamonds_K = createCard("diamonds_K",10)
    hearts_A = createCard("hearts_A",1)
    hearts_2 = createCard("hearts_2",2)
    hearts_3 = createCard("hearts_3",3)
    hearts_4 = createCard("hearts_4",4)
    hearts_5 = createCard("hearts_5",5)
    hearts_6 = createCard("hearts_6",6)
    hearts_7 = createCard("hearts_7",7)
    hearts_8 = createCard("hearts_8",8)
    hearts_9 = createCard("hearts_9",9)
    hearts_10 = createCard("hearts_10",10)
    hearts_J = createCard("hearts_J",10)
    hearts_Q = createCard("hearts_Q",10)
    hearts_K = createCard("hearts_K",10)
    spades_A = createCard("spades_A",1)
    spades_2 = createCard("spades_2",2)
    spades_3 = createCard("spades_3",3)
    spades_4 = createCard("spades_4",4)
    spades_5 = createCard("spades_5",5)
    spades_6 = createCard("spades_6",6)
    spades_7 = createCard("spades_7",7)
    spades_8 = createCard("spades_8",8)
    spades_9 = createCard("spades_9",9)
    spades_10 = createCard("spades_10",10)
    spades_J = createCard("spades_J",10)
    spades_Q = createCard("spades_Q",10)
    spades_K = createCard("spades_K",10)
    deck = list(deckDict.keys())
    random.shuffle(deck)

    #========== Pre-Round Variable Initialisations ==========
    WHITE = (255,255,255)
    BG_GREEN = (50,160,75)
    BG_YELLOW = (200,200,50)
    L_BLUE = (75,150,225)
    PLAYER_COORDS = ((35,630),(302,630),(569,630),(836,630),(1103,630))
    DEALER_COORDS = ((35,35),(302,35),(569,35),(836,35),(1103,35))
    running = True
    bet = 0
    textSettings = pygame.font.Font(None, 50)
    cardsCounter = 0
    deckIndex = 0
    freezeBet = False
    freezeMovement = False
    playerHand = [blank,blank,blank,blank,blank]
    dealerHand = [blank,blank,blank,blank,blank]
    temporaryDealer = [deck[-1],deck[-2]]
    resultStatus = ""
    roundOver = False

    #========== Actual Game ==========
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT: # Quits the window if terminal closes
                chips = 0
                bet = 0
                running = False 
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE: # Quits the window if [BACKSPACE] is pressed
                    chips = 0
                    bet = 0
                    running = False
                    return
                
                if not freezeBet: # Bet changing
                    if event.key == pygame.K_UP or event.key == pygame.K_w: # +100
                        if chips - 100 < 0:
                            bet += chips
                            chips = 0
                        else:
                            bet += 100
                            chips -= 100
                    if event.key == pygame.K_RIGHT or event.key == pygame.K_d: # +10
                        if chips - 10 < 0:
                            bet += chips
                            chips = 0
                        else:
                            bet += 10
                            chips -= 10                        
                    if event.key == pygame.K_DOWN or event.key == pygame.K_s: # -100
                        if bet - 100 < 0:
                            chips += bet
                            bet = 0
                        else:
                            chips += 100
                            bet -= 100
                    if event.key == pygame.K_LEFT or event.key == pygame.K_a: # -10
                        if bet - 10 < 0:
                            chips += bet
                            bet = 0
                        else:
                            chips += 10
                            bet -= 10
                    if event.key == pygame.K_RSHIFT: # All in
                        bet += chips
                        chips = 0
                    if event.key == pygame.K_LSHIFT: # All out
                        chips += bet
                        bet = 0                    

                if not freezeMovement:
                    if event.key == pygame.K_1 and cardsCounter == 0 and not freezeMovement: # shows first card
                        freezeBet = True
                        playerHand[0] , playerHand[1]= [deck[0] , deckDict[deck[0]]] , [deck[1] , deckDict[deck[1]]]
                        if deckDict[temporaryDealer[0]] == 10 or deckDict[temporaryDealer[0]] == 1:
                            deck[-1] , deck[-2] = deck[-2] , deck[-1]
                        dealerHand[0] = [deck[-1] , deckDict[deck[-1]]]
                        showCards()
                        givePlayerCard(0)
                        givePlayerCard(1)
                    if event.key == pygame.K_3 and cardsCounter == 2 and not freezeMovement:
                        givePlayerCard(2)
                    if event.key == pygame.K_4 and cardsCounter == 3 and not freezeMovement:
                        givePlayerCard(3)
                    if event.key == pygame.K_5 and cardsCounter == 4 and not freezeMovement:
                        givePlayerCard(4)
                        if handValue("player") <= 21:
                            endgame("win")
                
                if freezeBet and event.key == pygame.K_RETURN:
                    checkAgainstDealer()

        #--- Start of each frame initialisations ---
        screen.fill(BG_YELLOW)
        pygame.draw.polygon(screen,BG_GREEN,((10,10),(10,990),(1370,990),(1370,10)))
        pygame.display.set_caption("Harley's Blackjack v3.1.2")
        displayName = textSettings.render(f"{name}{chips}",True,WHITE)
        displayBet = textSettings.render(f"Bet: {bet}",True,WHITE)
        displayDealerName = textSettings.render("Dealer",True,WHITE)
        screen.blit(displayName,(60,550))
        screen.blit(displayBet,(60,590))
        screen.blit(displayDealerName,(60,390))
        #--- Display player / dealer hand ---
        showCards()

        #========== End of each frame lines ==========
        pygame.display.flip()
        clock.tick(60)
        if roundOver:
            break

#========== Game Running ==========
while not bet + chips == 0:
    Main()
pygame.quit()

print("\nThanks for playing\nThe card .png(s) were found at https://github.com/hanhaechi/playing-cards\nYou can suggest new game ideas or found bugs at https://forms.gle/wBqDsYA1d9fx4rbX8\n")
pygame.quit()
