import pygame   
from datetime import datetime

alarm_time = input("Enter alarm time (HH:MM)")




pygame.init()

screen = pygame.display.set_mode((480,480))
pygame.display.set_caption("PixelClock")
background = pygame.image.load("assets/Background.png")
background = pygame.transform.scale(background, (480,480))
idle1 = pygame.image.load("assets/character1.png")
idle2 = pygame.image.load("assets/character2.png")
idle1 = pygame.transform.scale(idle1, (240,240))
idle2 = pygame.transform.scale(idle2, (240,240))

idle_frames = [idle1, idle2]


running = True

while running:

    current_time = datetime.now().strftime("%H:%M")
    print(current_time)

    if current_time==alarm_time:
        print("Alarm")
        running=False

    current_frame = 0

    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN:
            print("Mouse Clicked")
            mouse_x,mouse_y = pygame.mouse.get_pos()
            print(mouse_x, mouse_y)
        if event.type == pygame.QUIT:
            running = False


    screen.fill((30,30,30))
    screen.blit(background, (0,0))
    screen.blit(idle_frames[current_frame], (100,200))
    pygame.display.update()

 

###pygame.mixer.music.load("alarm.wav")

###pygame.mixer.music.play()






pygame.quit()