import pygame
import os
import settings

screen = pygame.display.set_mode((settings.ScreenWidth, settings.ScreenHeight))

class player(pygame.sprite.Sprite):
    def __init__(self,char_type, x, y, scale,speed):
        super().__init__()
        self.char_type = char_type
        self.alive=True
        self.speed=speed
        self.direction = 1  # 1 for right, -1 for left
        self.jump=False
        self.in_air=True
        self.vel_y=0
        self.jump_count=0
        self.dash_count=0
        self.last_direction={pygame.K_a: None, pygame.K_d: None}
        self.dash_frames=0
        self.dash_direction=0
        self.flip=False  # Flag to track if the image should be flipped
        self.animation_list = []
        self.frame_index=0
        self.action=0 #0:idle, 1:run
        self.update_time = pygame.time.get_ticks()

        #####################LOADING ANIMATIONS###################
        animation_types = ["idle","run","jump","fall"]
        for animation in animation_types:
            #reset temp list of images
            temp_list=[]
            #count number of files in the folder
            num_of_frames=len(os.listdir(f"animations/{self.char_type}/{animation}"))
            for i in range(num_of_frames):
                img = pygame.image.load(f"animations/{self.char_type}/{animation}/{i}.png")
                img = pygame.transform.scale(img, (int(img.get_width() * scale), int(img.get_height() * scale)))
                temp_list.append(img)
            self.animation_list.append(temp_list)
            
        self.image=self.animation_list[self.action][self.frame_index]
        self.rect=self.image.get_rect()
        self.rect.center=(x,y)
    
    def draw(self):
        screen.blit(pygame.transform.flip(self.image, self.flip, False), self.rect)


    def move(self, moving_left, moving_right):
        #reset movement variables
        dx=0
        dy=0
        self.regenerate_energy()
        #jump
        if self.jump:
            if self.jump_count < self.max_jumps and self.can_jump():
                self.vel_y = -11
                self.jump_count += 1
                self.in_air = True
                self.on_jump()
            self.jump = False

    
        if self.dash_frames > 0:
            dx=self.dash_direction*settings.DashSpeed
            self.dash_frames-=1
        elif moving_left:
            dx = -self.speed
            self.flip=False
            self.direction=1
        elif moving_right:
            dx = self.speed
            self.flip=True
            self.direction=-1

        #gravity
        self.vel_y += settings.Gravity
        if self.vel_y > 10:
            self.vel_y = 10
        dy+=self.vel_y


        #collision detection
        if self.rect.bottom + dy > 500:
            dy=500-self.rect.bottom
            if self.in_air:
                self.jump_count=0
                self.dash_count=0
            self.vel_y=0
            self.in_air=False

        ####################update position (DONT TOUCH)#########################
        self.rect.x += dx
        self.rect.y += dy

    def handle_keydown(self, key):
        if key not in self.last_direction:
            return

        now = pygame.time.get_ticks()
        previous_tap = self.last_direction[key]
        dash_available = (
            not self.in_air
            or self.dash_count < self.max_dashes
        )

        if (
            previous_tap is not None
            and now - previous_tap <= settings.DoubleTapTime
            and dash_available
            and self.can_dash()
        ):
            self.dash_direction = -1 if key == pygame.K_a else 1
            self.dash_frames = settings.DashFrames

            if self.in_air:
                self.dash_count += 1

            self.on_dash()
            self.last_direction[key] = None
        else:
            self.last_direction[key] = now

    def update_action(self, new_action):
        if self.alive:
            #check if new action is different from previous one
            if new_action!=self.action:
                self.action = new_action
                #update animation settings
                self.frame_index = 0
                self.update_time = pygame.time.get_ticks()
    
    def update_animation(self):
        self.image=self.animation_list[self.action][self.frame_index]
        if pygame.time.get_ticks()-self.update_time > settings.AnimCooldown:
            self.update_time = pygame.time.get_ticks()
            self.frame_index+=1
            if self.frame_index >= len(self.animation_list[self.action]):
                self.frame_index = 0
    
    def can_jump(self):
        return True
    def on_jump(self):
        pass
    def can_dash(self):
        return True
    def on_dash(self):
        pass
    def regenerate_energy(self):
        pass


#######################SUBCLASS ANGEL#########################
class Angel(player):
    def __init__(self, x, y, scale, speed):
        super().__init__("Angel", x, y, scale, speed)
        self.max_jumps=settings.AngelMaxJumps
        self.max_dashes=settings.AngelMaxDashes
        self.energy =settings.Energy
        self.max_energy =settings.MaxEnergy
        self.jump_cost=settings.AngelJumpCost
        self.dash_cost=settings.AngelDashCost

    def can_jump(self):
        return self.energy>=self.jump_cost
    def on_jump(self):
        self.energy-=self.jump_cost
    def can_dash(self):
        return self.energy >= self.dash_cost
    def on_dash(self):
        self.energy -= self.dash_cost
    def regenerate_energy(self):
        self.energy = min(self.max_energy, self.energy + settings.EnergyRegen)
    def draw(self):
        super().draw()


#Energy Bar
"""
        pygame.draw.rect(screen, (40, 40, 40),
                         (bar_x, bar_y, bar_width, bar_height))
        pygame.draw.rect(screen, (40, 220, 80),
                         (bar_x, bar_y, fill_width, bar_height))
"""
###################SUBCLASS COWBOY#######################
class Cowboy(player):
    def __init__(self, x, y, scale, speed):
        super().__init__("Cowboy", x, y, scale, speed)
        self.max_dashes=0