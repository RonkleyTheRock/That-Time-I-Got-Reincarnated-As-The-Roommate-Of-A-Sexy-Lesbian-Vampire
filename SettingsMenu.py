import pygame
import settings
from pathlib import Path

def save_display_settings(fullscreen, volume):
    path=Path(settings.__file__)
    lines=path.read_text(encoding="utf-8").splitlines()

    updates={
        "Fullscreen": str(fullscreen),
        "Volume": str(volume),
    }
    found = set()
    for i, line in enumerate(lines):
        name = line.split("=", 1)[0].strip()
        if name in updates:
            lines[i] = f"{name} = {updates[name]}"
            found.add(name)

    for name, value in updates.items():
        if name not in found:
            lines.append(f"{name} = {value}")

    path.write_text("\n".join(lines) + "\n",encoding="utf-8")

def run_settings_menu():
    screen = pygame.display.get_surface()
    font = pygame.font.Font("assets/font.ttf", 32)
    small_font = pygame.font.Font("assets/font.ttf", 22)

    fullscreen = getattr(settings, "Fullscreen", False)
    volume = getattr(settings, "Volume", 0.5)
    message = ""

    screen_rect = pygame.Rect(420, 220, 300, 48)
    slider_rect = pygame.Rect(420, 340, 300, 8)
    slider_hitbox = pygame.Rect(410, 320, 320, 48)
    save_rect = pygame.Rect(420, 450, 140, 44)
    back_rect = pygame.Rect(580, 450, 140, 44)

    def set_volume_from_mouse(mouse_x):
        nonlocal volume
        volume = max(0.0, min(1.0, (mouse_x - slider_rect.x) / slider_rect.width))
        settings.Volume = volume
        if pygame.mixer.get_init():
            pygame.mixer.music.set_volume(volume)

    while True:
        screen.fill((245, 245, 245))

        title = font.render("Settings", True, (25, 25, 25))
        screen.blit(title, title.get_rect(center=(screen.get_width() // 2, 100)))

        screen.blit(small_font.render("Screen", True, (30, 30, 30)), (280, 230))
        pygame.draw.rect(screen, (255, 255, 255), screen_rect)
        pygame.draw.rect(screen, (70, 70, 70), screen_rect, 1)

        mode="Full screen" if fullscreen else "Windowed (1000x800)"
        ModeText=small_font.render(mode, True, (20, 20, 20))
        screen.blit(ModeText, (screen_rect.x + 12, screen_rect.y + 11))

        screen.blit(small_font.render("Volume", True, (30, 30, 30)), (280, 320))
        pygame.draw.rect(screen, (100, 100, 100), slider_rect)
        knob_x = slider_rect.x + int(volume * slider_rect.width)
        pygame.draw.circle(screen, (40, 100, 200), (knob_x, slider_rect.centery), 12)

        volume_text = small_font.render(f"{round(volume * 100)}%", True, (30, 30, 30))
        screen.blit(volume_text, (740, 330))

        for rect, label in ((save_rect, "Save"), (back_rect, "Back")):
            pygame.draw.rect(screen, (220, 220, 220), rect)
            pygame.draw.rect(screen, (70, 70, 70), rect, 1)
            text = small_font.render(label, True, (20, 20, 20))
            screen.blit(text, text.get_rect(center=rect.center))

        if message:
            screen.blit(small_font.render(message, True, (30, 100, 30)), (420, 410))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return screen

            if event.type == pygame.MOUSEBUTTONDOWN:
                if screen_rect.collidepoint(event.pos):
                    fullscreen = not fullscreen
                elif slider_hitbox.collidepoint(event.pos):
                    set_volume_from_mouse(event.pos[0])
                elif save_rect.collidepoint(event.pos):
                    settings.Fullscreen = fullscreen
                    settings.Volume = volume
                    save_display_settings(fullscreen, volume)
                    message = "Saved. Restart the game to apply screen mode."
                elif back_rect.collidepoint(event.pos):
                    return screen

            if event.type == pygame.MOUSEMOTION and pygame.mouse.get_pressed()[0]:
                if slider_hitbox.collidepoint(event.pos):
                    set_volume_from_mouse(event.pos[0])

        pygame.display.update()