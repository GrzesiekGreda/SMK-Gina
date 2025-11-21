"""
Gina Sisters - Klasyczna gra platformowa w stylu Commodore 64
Inspirowana legendą "The Great Gianna Sisters" z 1987 roku
Prawdziwa gra 2D z pygame!
"""

import pygame
import random
import sys
import time
from datetime import datetime
from typing import List, Tuple


def greet(name: str = "World") -> str:
    """Return a greeting message."""
    return f"Hello, {name}!"


def get_system_info() -> dict:
    """Get basic system information."""
    return {
        "python_version": sys.version,
        "current_time": datetime.now().isoformat(),
        "platform": sys.platform,
    }


class GinaSistersVideoGame:
    """Prawdziwa gra wideo Gina Sisters z pygame!"""
    
    def __init__(self):
        # Inicjalizacja pygame
        pygame.init()
        
        # Ustawienia okna
        self.SCREEN_WIDTH = 1024
        self.SCREEN_HEIGHT = 768
        self.screen = pygame.display.set_mode((self.SCREEN_WIDTH, self.SCREEN_HEIGHT))
        pygame.display.set_caption("Gina Sisters - Klasyczna Platformówka C64")
        
        # Zegar dla FPS
        self.clock = pygame.time.Clock()
        self.FPS = 60
        
        # Kolory (paleta C64)
        self.COLORS = {
            'BLACK': (0, 0, 0),
            'WHITE': (255, 255, 255),
            'RED': (136, 57, 50),
            'CYAN': (103, 182, 189),
            'PURPLE': (139, 63, 150),
            'GREEN': (85, 160, 73),
            'BLUE': (64, 49, 141),
            'YELLOW': (191, 206, 114),
            'ORANGE': (139, 84, 41),
            'BROWN': (87, 66, 0),
            'LIGHT_RED': (184, 105, 98),
            'DARK_GREY': (80, 80, 80),
            'GREY': (120, 120, 120),
            'LIGHT_GREEN': (148, 224, 137),
            'LIGHT_BLUE': (120, 105, 196),
            'LIGHT_GREY': (159, 159, 159)
        }
        
        # Ustawienia gry
        self.player_x = 100
        self.player_y = 600
        self.player_width = 32
        self.player_height = 32
        self.velocity_y = 0
        self.on_ground = False
        self.player_speed = 5
        self.score = 0
        self.lives = 3
        self.level = 1
        self.game_running = True
        self.game_state = "menu"  # menu, playing, game_over
        
        # Platformy (x, y, width, height)
        self.platforms = [
            # Podłoga
            (0, 720, self.SCREEN_WIDTH, 48),
            # Środkowe platformy
            (200, 600, 200, 32),
            (500, 500, 200, 32),
            (800, 400, 200, 32),
            # Górne platformy
            (100, 300, 150, 32),
            (400, 200, 200, 32),
            (750, 150, 150, 32)
        ]
        
        # Wrogowie [x, y, direction, speed]
        self.enemies = [
            [220, 568, 1, 2],   # Na pierwszej platformie
            [520, 468, -1, 2],  # Na drugiej platformie
            [420, 168, 1, 1.5], # Na górnej platformie
        ]
        
        # Monety (x, y)
        self.coins = [
            (250, 570), (350, 570), (550, 470), (650, 470),
            (850, 370), (950, 370), (450, 170), (550, 170),
            (120, 270), (200, 270), (800, 120), (850, 120)
        ]
        
        # Fizyka
        self.GRAVITY = 0.8
        self.JUMP_FORCE = -18
        
        # Fonty
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 32)
        self.font_small = pygame.font.Font(None, 24)
        
        # Dźwięki (inicjalizacja bez plików)
        try:
            pygame.mixer.init()
        except:
            print("Audio nie jest dostępne")
            
    def create_player_surface(self):
        """Tworzy sprite gracza."""
        surface = pygame.Surface((self.player_width, self.player_height))
        surface.fill(self.COLORS['CYAN'])
        
        # Rysuj prostą postać (Gina)
        # Głowa
        pygame.draw.circle(surface, self.COLORS['LIGHT_RED'], (16, 8), 6)
        # Ciało  
        pygame.draw.rect(surface, self.COLORS['PURPLE'], (12, 14, 8, 12))
        # Nogi
        pygame.draw.rect(surface, self.COLORS['BLUE'], (10, 26, 4, 6))
        pygame.draw.rect(surface, self.COLORS['BLUE'], (18, 26, 4, 6))
        
        return surface
        
    def create_enemy_surface(self):
        """Tworzy sprite wroga."""
        surface = pygame.Surface((24, 24))
        surface.fill(self.COLORS['RED'])
        
        # Prosty wróg - czerwony kwadrat z oczami
        pygame.draw.rect(surface, self.COLORS['DARK_GREY'], (0, 0, 24, 24))
        pygame.draw.circle(surface, self.COLORS['WHITE'], (8, 8), 3)
        pygame.draw.circle(surface, self.COLORS['WHITE'], (16, 8), 3)
        pygame.draw.circle(surface, self.COLORS['BLACK'], (8, 8), 1)
        pygame.draw.circle(surface, self.COLORS['BLACK'], (16, 8), 1)
        
        return surface
        
    def create_coin_surface(self):
        """Tworzy sprite monety."""
        surface = pygame.Surface((16, 16))
        surface.fill(self.COLORS['BLACK'])
        surface.set_colorkey(self.COLORS['BLACK'])  # Przezroczyste tło
        
        # Złota moneta
        pygame.draw.circle(surface, self.COLORS['YELLOW'], (8, 8), 8)
        pygame.draw.circle(surface, self.COLORS['ORANGE'], (8, 8), 6)
        pygame.draw.circle(surface, self.COLORS['YELLOW'], (8, 8), 4)
        
        return surface
    
    def check_platform_collision(self, x, y, width, height):
        """Sprawdza kolizję z platformami."""
        player_rect = pygame.Rect(x, y, width, height)
        
        for platform in self.platforms:
            plat_rect = pygame.Rect(platform[0], platform[1], platform[2], platform[3])
            if player_rect.colliderect(plat_rect):
                return plat_rect
        return None
    
    def check_coin_collision(self):
        """Sprawdza kolizję z monetami."""
        player_rect = pygame.Rect(self.player_x, self.player_y, self.player_width, self.player_height)
        
        for coin in self.coins[:]:  # Kopia listy
            coin_rect = pygame.Rect(coin[0], coin[1], 16, 16)
            if player_rect.colliderect(coin_rect):
                self.coins.remove(coin)
                self.score += 100
                # Tutaj można dodać dźwięk
    
    def update_enemies(self):
        """Aktualizuje pozycje wrogów."""
        for enemy in self.enemies:
            # Ruch wroga
            enemy[0] += enemy[2] * enemy[3]
            
            # Sprawdź kolizję z krawędziami platform
            collision_found = False
            for platform in self.platforms:
                if (platform[1] <= enemy[1] + 24 <= platform[1] + platform[3] and
                    platform[0] <= enemy[0] <= platform[0] + platform[2]):
                    collision_found = True
                    break
            
            # Odbij jeśli zbliża się do krawędzi
            if not collision_found or enemy[0] <= 50 or enemy[0] >= self.SCREEN_WIDTH - 50:
                enemy[2] *= -1  # Zmień kierunek
    
    def check_enemy_collision(self) -> bool:
        """Sprawdza kolizję z wrogami."""
        player_rect = pygame.Rect(self.player_x, self.player_y, self.player_width, self.player_height)
        
        for enemy in self.enemies:
            enemy_rect = pygame.Rect(enemy[0], enemy[1], 24, 24)
            if player_rect.colliderect(enemy_rect):
                return True
        return False
    
    def update_physics(self):
        """Aktualizuje fizykę gracza."""
        # Grawitacja
        if not self.on_ground:
            self.velocity_y += self.GRAVITY
        
        # Ruch pionowy
        new_y = self.player_y + self.velocity_y
        
        # Sprawdź kolizję z platformami
        collision = self.check_platform_collision(self.player_x, new_y, self.player_width, self.player_height)
        
        if collision and self.velocity_y > 0:  # Spadanie na platformę
            self.player_y = collision.top - self.player_height
            self.velocity_y = 0
            self.on_ground = True
        elif collision and self.velocity_y < 0:  # Uderzenie głową w platformę
            self.player_y = collision.bottom
            self.velocity_y = 0
        else:
            self.player_y = new_y
            self.on_ground = False
        
        # Sprawdź czy gracz spadł z mapy
        if self.player_y > self.SCREEN_HEIGHT:
            self.lives -= 1
            self.player_x = 100
            self.player_y = 600
            self.velocity_y = 0
    
    def handle_input(self):
        """Obsługuje sterowanie pygame."""
        keys = pygame.key.get_pressed()
        
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            new_x = max(0, self.player_x - self.player_speed)
            # Sprawdź kolizję poziomą
            if not self.check_platform_collision(new_x, self.player_y, self.player_width, self.player_height):
                self.player_x = new_x
                
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            new_x = min(self.SCREEN_WIDTH - self.player_width, self.player_x + self.player_speed)
            # Sprawdź kolizję poziomą
            if not self.check_platform_collision(new_x, self.player_y, self.player_width, self.player_height):
                self.player_x = new_x
                
        if (keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]) and self.on_ground:
            self.velocity_y = self.JUMP_FORCE
            self.on_ground = False
    
    def draw_menu(self):
        """Rysuje menu główne."""
        # Tło gradientowe
        for y in range(self.SCREEN_HEIGHT):
            color_intensity = int(50 + (y / self.SCREEN_HEIGHT) * 100)
            color = (color_intensity // 4, color_intensity // 6, color_intensity)
            pygame.draw.line(self.screen, color, (0, y), (self.SCREEN_WIDTH, y))
        
        # Tytuł
        title_text = self.font_large.render("GINA SISTERS", True, self.COLORS['YELLOW'])
        subtitle_text = self.font_medium.render("Klasyczna Platformówka C64", True, self.COLORS['CYAN'])
        
        title_rect = title_text.get_rect(center=(self.SCREEN_WIDTH//2, 200))
        subtitle_rect = subtitle_text.get_rect(center=(self.SCREEN_WIDTH//2, 250))
        
        self.screen.blit(title_text, title_rect)
        self.screen.blit(subtitle_text, subtitle_rect)
        
        # Menu opcje
        menu_options = [
            "Naciśnij SPACJĘ aby rozpocząć",
            "Strzałki/WASD - ruch",
            "SPACJA - skok", 
            "ESC - wyjście"
        ]
        
        for i, option in enumerate(menu_options):
            text = self.font_small.render(option, True, self.COLORS['WHITE'])
            text_rect = text.get_rect(center=(self.SCREEN_WIDTH//2, 350 + i * 30))
            self.screen.blit(text, text_rect)
    
    def draw_game(self):
        """Renderuje grę 2D."""
        # Tło nieba
        self.screen.fill(self.COLORS['LIGHT_BLUE'])
        
        # Chmury (proste białe elipsy)
        for i in range(5):
            x = (i * 200 + 100) % self.SCREEN_WIDTH
            y = 50 + (i * 30) % 100
            pygame.draw.ellipse(self.screen, self.COLORS['WHITE'], (x, y, 80, 30))
        
        # Rysuj platformy
        for platform in self.platforms:
            # Platforma
            pygame.draw.rect(self.screen, self.COLORS['GREEN'], platform)
            # Obramowanie
            pygame.draw.rect(self.screen, self.COLORS['DARK_GREY'], platform, 2)
            
            # Tekstura trawy na górze
            for x in range(platform[0], platform[0] + platform[2], 8):
                pygame.draw.line(self.screen, self.COLORS['LIGHT_GREEN'], 
                               (x, platform[1]), (x, platform[1] - 4), 2)
        
        # Rysuj monety
        coin_surface = self.create_coin_surface()
        for coin in self.coins:
            self.screen.blit(coin_surface, coin)
        
        # Rysuj wrogów
        enemy_surface = self.create_enemy_surface()
        for enemy in self.enemies:
            self.screen.blit(enemy_surface, (enemy[0], enemy[1]))
        
        # Rysuj gracza
        player_surface = self.create_player_surface()
        self.screen.blit(player_surface, (self.player_x, self.player_y))
        
        # UI - Wynik, życia, monety
        score_text = self.font_medium.render(f"WYNIK: {self.score:06d}", True, self.COLORS['YELLOW'])
        lives_text = self.font_medium.render(f"ŻYCIA: {'♥' * self.lives}", True, self.COLORS['RED'])
        coins_text = self.font_medium.render(f"MONETY: {len(self.coins)}", True, self.COLORS['YELLOW'])
        
        self.screen.blit(score_text, (10, 10))
        self.screen.blit(lives_text, (10, 40))
        self.screen.blit(coins_text, (10, 70))
        
        # Instrukcje
        if len(self.coins) > 8:  # Pokaż na początku
            instruction_text = self.font_small.render("Zbieraj monety i unikaj wrogów!", True, self.COLORS['WHITE'])
            self.screen.blit(instruction_text, (self.SCREEN_WIDTH//2 - 150, 100))
    
    def draw_game_over(self):
        """Rysuje ekran game over."""
        # Ciemne tło
        self.screen.fill(self.COLORS['BLACK'])
        
        # Tekst Game Over
        game_over_text = self.font_large.render("GAME OVER", True, self.COLORS['RED'])
        score_text = self.font_medium.render(f"Końcowy wynik: {self.score}", True, self.COLORS['YELLOW'])
        restart_text = self.font_small.render("R - restart, ESC - wyjście", True, self.COLORS['WHITE'])
        
        game_over_rect = game_over_text.get_rect(center=(self.SCREEN_WIDTH//2, self.SCREEN_HEIGHT//2 - 50))
        score_rect = score_text.get_rect(center=(self.SCREEN_WIDTH//2, self.SCREEN_HEIGHT//2))
        restart_rect = restart_text.get_rect(center=(self.SCREEN_WIDTH//2, self.SCREEN_HEIGHT//2 + 50))
        
        self.screen.blit(game_over_text, game_over_rect)
        self.screen.blit(score_text, score_rect)
        self.screen.blit(restart_text, restart_rect)
    
    def draw_victory(self):
        """Rysuje ekran zwycięstwa."""
        # Złote tło
        for y in range(self.SCREEN_HEIGHT):
            color_intensity = int(100 + (y / self.SCREEN_HEIGHT) * 155)
            color = (color_intensity, color_intensity // 2, 0)
            pygame.draw.line(self.screen, color, (0, y), (self.SCREEN_WIDTH, y))
        
        # Tekst zwycięstwa
        victory_text = self.font_large.render("POZIOM UKOŃCZONY!", True, self.COLORS['YELLOW'])
        score_text = self.font_medium.render(f"Twój wynik: {self.score}", True, self.COLORS['WHITE'])
        restart_text = self.font_small.render("R - nowy poziom, ESC - wyjście", True, self.COLORS['BLACK'])
        
        victory_rect = victory_text.get_rect(center=(self.SCREEN_WIDTH//2, self.SCREEN_HEIGHT//2 - 50))
        score_rect = score_text.get_rect(center=(self.SCREEN_WIDTH//2, self.SCREEN_HEIGHT//2))
        restart_rect = restart_text.get_rect(center=(self.SCREEN_WIDTH//2, self.SCREEN_HEIGHT//2 + 50))
        
        self.screen.blit(victory_text, victory_rect)
        self.screen.blit(score_text, score_rect)
        self.screen.blit(restart_text, restart_rect)
    
    def reset_game(self):
        """Resetuje grę do początkowego stanu."""
        self.player_x = 100
        self.player_y = 600
        self.velocity_y = 0
        self.on_ground = False
        self.score = 0
        self.lives = 3
        
        # Przywróć monety
        self.coins = [
            (250, 570), (350, 570), (550, 470), (650, 470),
            (850, 370), (950, 370), (450, 170), (550, 170),
            (120, 270), (200, 270), (800, 120), (850, 120)
        ]
        
        # Resetuj wrogów
        self.enemies = [
            [220, 568, 1, 2],
            [520, 468, -1, 2],
            [420, 168, 1, 1.5],
        ]
        
        self.game_state = "menu"

    def play(self):
        """Główna pętla gry pygame."""
        running = True
        
        while running:
            # Obsługa zdarzeń
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        if self.game_state == "menu":
                            running = False
                        else:
                            self.game_state = "menu"
                            
                    elif event.key == pygame.K_SPACE:
                        if self.game_state == "menu":
                            self.game_state = "playing"
                            
                    elif event.key == pygame.K_r:
                        if self.game_state in ["game_over", "victory"]:
                            self.reset_game()
            
            # Logika gry w zależności od stanu
            if self.game_state == "playing":
                self.handle_input()
                self.update_physics()
                self.update_enemies()
                self.check_coin_collision()
                
                # Sprawdź kolizję z wrogami
                if self.check_enemy_collision():
                    self.lives -= 1
                    if self.lives > 0:
                        self.player_x = 100
                        self.player_y = 600
                        self.velocity_y = 0
                        # Krótka pauza po stracie życia
                        pygame.time.wait(500)
                    else:
                        self.game_state = "game_over"
                
                # Sprawdź zwycięstwo
                if not self.coins:
                    self.game_state = "victory"
            
            # Renderowanie
            if self.game_state == "menu":
                self.draw_menu()
            elif self.game_state == "playing":
                self.draw_game()
            elif self.game_state == "game_over":
                self.draw_game_over()
            elif self.game_state == "victory":
                self.draw_victory()
            
            pygame.display.flip()
            self.clock.tick(self.FPS)
        
        pygame.quit()


def play_gina_sisters():
    """Uruchom prawdziwą grę wideo Gina Sisters."""
    try:
        print("🎮 Uruchamianie Gina Sisters - Gra Wideo...")
        print("🖥️  Otwieranie okna gry...")
        
        game = GinaSistersVideoGame()
        game.play()
        
        print("\n👋 Dziękujemy za grę w Gina Sisters!")
        
    except pygame.error as e:
        print(f"\n❌ Błąd pygame: {e}")
        print("💡 Sprawdź czy pygame jest poprawnie zainstalowany")
    except Exception as e:
        print(f"\n❌ Błąd gry: {e}")
        print("💡 Sprawdź instalację pygame: pip install pygame")
        import traceback
        traceback.print_exc()


def show_c64_intro():
    """Pokaż intro w stylu Commodore 64."""
    print("█" * 60)
    print("█" + " " * 58 + "█")
    print("█" + " " * 15 + "COMMODORE 64" + " " * 31 + "█")
    print("█" + " " * 58 + "█") 
    print("█" + " " * 12 + "64K RAM SYSTEM  38911 BASIC BYTES FREE" + " " * 9 + "█")
    print("█" + " " * 58 + "█")
    print("█" + " " * 18 + "GINA SISTERS 1987" + " " * 23 + "█")
    print("█" + " " * 16 + "KLASYCZNA PLATFORMÓWKA" + " " * 21 + "█")
    print("█" + " " * 58 + "█")
    print("█" * 60)


def show_menu() -> str:
    """Display game menu and get user choice."""
    print("\n╔══════════════════════════════════════════╗")
    print("║              GINA SISTERS MENU           ║") 
    print("╚══════════════════════════════════════════╝")
    print()
    print("1. 🎮 Zagraj w GINA SISTERS (Prawdziwa Gra 2D!)")
    print("2. ℹ️  Pokaż informacje o systemie")
    print("3. 🎵 O grze 'The Great Gianna Sisters'")
    print("4. 👋 Wyjście")
    
    choice = input("\nWybierz opcję (1-4): ").strip()
    return choice


def show_game_info():
    """Pokaż informacje o oryginalnej grze."""
    print("\n╔═══════════════════════════════════════════════════════════╗")
    print("║                THE GREAT GIANNA SISTERS                   ║")
    print("║                   Historia Gry                            ║")
    print("╚═══════════════════════════════════════════════════════════╝")
    print()
    print("📅 Rok wydania: 1987")
    print("🖥️  Platforma: Commodore 64, Amiga, Atari ST")
    print("👨‍💻 Deweloper: Time Warp Productions")
    print("🎨 Grafika: Manfred Trenz")
    print("🎵 Muzyka: Chris Hülsbeck")
    print()
    print("📖 HISTORIA:")
    print("   Gianna Sisters była klasyczną grą platformową,")
    print("   która stała się legendą lat 80. Gra była bardzo")
    print("   podobna do Super Mario Bros, co spowodowało")
    print("   prawne problemy z Nintendo.")
    print()
    print("🎮 ROZGRYWKA:")
    print("   - 33 poziomy pełne przygód")
    print("   - Zbieranie monet i power-upów")
    print("   - Walka z różnymi wrogami")
    print("   - Klasyczna fizyka platformówki")
    print()
    print("🏆 DZIEDZICTWO:")
    print("   Mimo prawnych problemów, gra pozostała kultowa")
    print("   i doczekała się wielu remake'ów i duchowych")
    print("   następców.")
    print()
    input("Naciśnij Enter aby wrócić do menu...")


def main():
    """Main application entry point."""
    # Intro w stylu C64
    import os
    os.system('cls' if os.name == 'nt' else 'clear')
    
    show_c64_intro()
    print()
    print(greet("Graczu"))
    print()
    print("🕹️  Witaj w klasycznej grze platformowej!")
    print("🎮 Inspirowane 'The Great Gianna Sisters' z 1987")
    
    while True:
        try:
            choice = show_menu()
            
            if choice == "1":
                play_gina_sisters()
            elif choice == "2":
                print("\n💻 Informacje o systemie:")
                print("─" * 40)
                info = get_system_info()
                print(f"🐍 Python: {info['python_version']}")
                print(f"💻 Platforma: {info['platform']}")
                print(f"🕐 Czas: {info['current_time']}")
                input("\nNaciśnij Enter aby wrócić...")
            elif choice == "3":
                show_game_info()
            elif choice == "4":
                print("\n╔════════════════════════════════════════╗")
                print("║        DZIĘKUJEMY ZA GRĘ!              ║")
                print("║      GINA SISTERS - READY.             ║")
                print("╚════════════════════════════════════════╝")
                print("🎮 Commodore 64 forever!")
                break
            else:
                print("❌ Nieprawidłowa opcja! Wybierz 1-4.")
                input("Naciśnij Enter aby kontynuować...")
                
        except KeyboardInterrupt:
            print("\n\n👋 Dziękujemy za grę w Gina Sisters!")
            print("🕹️  Commodore 64 żyje w naszych sercach!")
            break
        except Exception as e:
            print(f"❌ Wystąpił błąd: {e}")
            print("🔄 Spróbuj ponownie.")
            input("Naciśnij Enter aby kontynuować...")


if __name__ == "__main__":
    main()
