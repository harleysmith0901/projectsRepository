import pygame , time , random

#========== Terminal Output ==========
print("")
while True: # Name validation
    name = (input("Enter the user's name: ").strip().title()) + "'s "
    if name == "'s ":
        print("Please enter a name")
        continue
    break
print("\n========== KeyBinds ==========\n[BACKSPACE] | Exit window\n[UP_ARROW] | Increase bet by 100\n[RIGHT_ARROW] | Increase bet by 10\n[DOWN_ARROW] | Decrease bet by 100\n[LEFT_ARROW] | Decrease bet by 10")

#========== Window Creation ==========
pygame.init()

#========== Variable Initialisations (Only once) ==========
chips = 1000
bet = 0

#========== Main Program ==========
def Main():
    #========== Global Values ==========
    global chips , bet , name

    #========== Functions ==========
    ...

    screen = pygame.display.set_mode((1380,1000))
    clock = pygame.time.Clock()

    #========== Pre-Game Variable Initialisations ==========
    running = True
    bet = 0
    textSettings = pygame.font.Font(None, 50)
    WHITE = (255,255,255)
    BG_GREEN = (50,160,75)
    BG_YELLOW = (200,200,50)
    L_BLUE = (75,150,225)
    #========== Actual Game ==========
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT: # Quits the window if terminal closes
                chips = 0
                bet = 0
                running = False 
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE: # Quits the window if [BACKSPACE] is pressed
                    chips = 0
                    bet = 0
                    running = False
                    return

        #--- Start of each frame initialisations ---
        screen.fill(BG_YELLOW)
        pygame.draw.polygon(screen,BG_GREEN,((10,10),(10,990),(1370,990),(1370,10)))
        pygame.display.set_caption("Harley's Blackjack v3.0 (In Development)")
        bet = 0

        #========== End of each frame lines ==========
        pygame.display.flip()
        clock.tick(60)

#========== Game Running ==========
while not bet + chips == 0:
    Main()
print("Thanks for playing\nYou can suggest new game ideas or found bugs at https://forms.gle/wBqDsYA1d9fx4rbX8")
pygame.quit()