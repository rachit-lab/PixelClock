import pygame   
from datetime import datetime

pygame.init()

pygame.draw.rect

current_scene = "main"

alarm_time = input("Enter alarm time (HH:MM)")

font = pygame.font.Font(None,36)
alarm_text = font.render(alarm_time, True, (255,255,255))
setting = font.render("Settings",True,(0,255,255))
settings_button = pygame.Rect(350,20,100,40)

pygame.mixer.music.load("assets/COMCell_Iphone ringtone alarm (ID 0451)_BigSoundBank.com.wav")
pygame.mixer.music.set_volume(1.0)
pygame.mixer.music.play()

screen = pygame.display.set_mode((480,480), pygame.NOFRAME)
pygame.display.set_caption("PixelClock")
background = pygame.image.load("assets/Background.png")
background = pygame.transform.scale(background, (480,480))
idle1 = pygame.image.load("assets/character1.png")
idle2 = pygame.image.load("assets/character2.png")
idle1 = pygame.transform.scale(idle1, (240,240))
idle2 = pygame.transform.scale(idle2, (240,240))

idle_frames = [idle1, idle2]


settings_screen = pygame.display.set_mode((480,480), pygame.NOFRAME)

running = True

while running:

    if current_scene == "main":

        current_time = datetime.now().strftime("%H:%M:%S")
        print(current_time)

        present_time = font.render(current_time, True, (255,255,255))

        if current_time==alarm_time:
            print("Alarm")
            running=False
            
    
        
        

        current_frame = 0
        mouse_pos = pygame.mouse.get_pos()
        for event in pygame.event.get():
            if settings_button.collidepoint(mouse_pos):
                current_scene = "settings"

            if event.type == pygame.QUIT:
                running = False


        screen.fill((30,30,30))
        screen.blit(background, (0,0))
        screen.blit(idle_frames[current_frame], (100,200))
        screen.blit(alarm_text, (20,20))
        
        pygame.draw.rect(screen, 'red', settings_button)
        screen.blit(setting, (350,20))
        screen.blit(present_time, (175,20))

    elif current_scene == "settings":
        while running:
            settings_screen.fill((30,30,30))


        
        
        
        
        
    pygame.display.update()

 





pygame.quit()