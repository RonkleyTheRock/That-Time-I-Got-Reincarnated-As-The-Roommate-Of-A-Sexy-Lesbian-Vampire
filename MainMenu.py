import pygame
import settings
import game
import SettingsMenu


#initialising pygame
pygame.init()

class Button():
	def __init__(self, image, pos, text_input, font, base_color, hovering_color):
		self.image = image
		self.x_pos = pos[0]
		self.y_pos = pos[1]
		self.font = font
		self.base_color, self.hovering_color = base_color, hovering_color
		self.text_input = text_input
		self.text = self.font.render(self.text_input, True, self.base_color)
		if self.image is None:
			self.image = self.text
		self.rect = self.image.get_rect(center=(self.x_pos, self.y_pos))
		self.text_rect = self.text.get_rect(center=(self.x_pos, self.y_pos))

	def update(self, screen):
		if self.image is not None:
			screen.blit(self.image, self.rect)
		screen.blit(self.text, self.text_rect)

	def checkForInput(self, position):
		if position[0] in range(self.rect.left, self.rect.right) and position[1] in range(self.rect.top, self.rect.bottom):
			return True
		return False

	def changeColor(self, position):
		if position[0] in range(self.rect.left, self.rect.right) and position[1] in range(self.rect.top, self.rect.bottom):
			self.text = self.font.render(self.text_input, True, self.hovering_color)
		else:
			self.text = self.font.render(self.text_input, True, self.base_color)


#making da screen
if settings.Fullscreen:
    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
else:
    screen = pygame.display.set_mode((1000, 800))
pygame.display.set_caption("Demo")



#making fonts
def MainMenuFont(size):
    return pygame.font.Font("assets/font.ttf", size)


moving_left=False
moving_right=False





def main_menu():
    while True:
        screen.fill("white")
        MousePos=pygame.mouse.get_pos()
        MenuText= MainMenuFont(100).render("MAIN MENU",True,"#000000")
        MenuRect=MenuText.get_rect(center=(500,100))

        PlayButton=Button(image=pygame.image.load("assets/guh.png"),pos=(500,250), text_input="PLAY",font=MainMenuFont(75), base_color="#000000", hovering_color="White")

        SettingsButton=Button(image=pygame.image.load("assets/guh.png"),pos=(500,400), text_input="SETTINGS",font=MainMenuFont(75), base_color="#000000", hovering_color="White")

        QuitButton=Button(image=pygame.image.load("assets/guh.png"),pos=(500,550), text_input="QUIT",font=MainMenuFont(75), base_color="#000000", hovering_color="White")
        
        screen.blit(MenuText,MenuRect)
        
        for button in [PlayButton, SettingsButton,QuitButton]:
            button.changeColor(MousePos)
            button.update(screen)

        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()
                raise SystemExit
            if event.type==pygame.MOUSEBUTTONDOWN:
                if PlayButton.checkForInput(MousePos):
                    Game()
                if SettingsButton.checkForInput(MousePos):
                    Settings()
                if QuitButton.checkForInput(MousePos):
                    pygame.quit()
                    raise SystemExit
        pygame.display.update()


def Game():
	game.DungeonLoop(moving_left,moving_right)

def Settings():
	global screen
	screen=SettingsMenu.run_settings_menu()

main_menu()

pygame.quit()
