import pygame
from .paddle import Paddle
from .ball import Ball
import time
import sys
import random

WHITE = (255, 255, 255)

class GameEngine:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.paddle_width = 10
        self.paddle_height = 100

        self.player = Paddle(10, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ball = Ball(width // 2, height // 2, 7, 7, width, height)

        self.player_score = 0
        self.ai_score = 0
        self.font = pygame.font.SysFont("Arial", 30)

        # --- Match structure variables ---
        self.points_to_win_round = 5          # Each round is up to 5 points
        self.best_of = 5                      # Default: Best of 5 rounds
        self.player_round_wins = 0
        self.ai_round_wins = 0

        # --- 🎵 Initialize sounds safely ---
        try:
            self.sound_paddle = pygame.mixer.Sound("sounds/paddle_hit.wav")
        except Exception:
            self.sound_paddle = None

        try:
            self.sound_wall = pygame.mixer.Sound("sounds/wall_bounce.wav")
        except Exception:
            self.sound_wall = None

        try:
            self.sound_score = pygame.mixer.Sound("sounds/score.wav")
        except Exception:
            self.sound_score = None


    def check_round_winner(self, screen):
        """Handle end of each round and update round wins."""
        if self.player_score >= self.points_to_win_round or self.ai_score >= self.points_to_win_round:
            # Determine round winner
            round_winner = "Player" if self.player_score >= self.points_to_win_round else "AI"
            if round_winner == "Player":
                self.player_round_wins += 1
            else:
                self.ai_round_wins += 1

            # Show round winner message
            text_surface = self.font.render(f"{round_winner} wins this round!", True, WHITE)
            text_rect = text_surface.get_rect(center=(self.width // 2, self.height // 2))
            screen.blit(text_surface, text_rect)
            pygame.display.flip()
            pygame.time.delay(1500)

            # Reset points for next round
            self.player_score = 0
            self.ai_score = 0
            self.ball.reset()
            self.ball.x = self.width // 2
            self.ball.y = self.height // 2
            self.ball.velocity_x = 5 if self.ball.velocity_x >= 0 else -5
            self.ball.velocity_y = random.choice([-3, 3])

            # Check if the entire match is over
            rounds_to_win = self.best_of // 2 + 1
            if self.player_round_wins >= rounds_to_win or self.ai_round_wins >= rounds_to_win:
                winner_text = "Player Wins the Match!" if self.player_round_wins >= rounds_to_win else "AI Wins the Match!"
                self.display_match_over(screen, winner_text)

    def display_menu(self,screen):

        screen.fill((0, 0, 0))
        text_surface = self.font.render("Welcome to Ping Pong Game!", True, WHITE)
        text_rect = text_surface.get_rect(center=(self.width // 2, self.height // 3))
        screen.blit(text_surface, text_rect)

        options = [
            "Press 3 for Best of 3",
            "Press 5 for Best of 5",
            "Press 7 for Best of 7",
            "Press ESC to Exit"
        ]
        for i, opt in enumerate(options):
            opt_surface = self.font.render(opt, True, (200, 200, 200))
            opt_rect = opt_surface.get_rect(center=(self.width // 2, self.height // 2 + i * 40))
            screen.blit(opt_surface, opt_rect)

        pygame.display.flip()

        # Wait for user input
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_3:
                        self.best_of = 3
                        waiting = False
                    elif event.key == pygame.K_5:
                        self.best_of = 5
                        waiting = False
                    elif event.key == pygame.K_7:
                        self.best_of = 7
                        waiting = False
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()

            pygame.time.wait(100)

        # Reset match
        self.player_round_wins = 0
        self.ai_round_wins = 0
        self.player_score = 0
        self.ai_score = 0
        self.ball.reset()
        self.ball.x = self.width // 2
        self.ball.y = self.height // 2
        self.ball.velocity_x = 5 if self.ball.velocity_x >= 0 else -5
        self.ball.velocity_y = random.choice([-3, 3])

    def display_match_over(self, screen, winner_text):
        """Show final winner and replay menu."""
        screen.fill((0, 0, 0))
        text_surface = self.font.render(winner_text, True, WHITE)
        text_rect = text_surface.get_rect(center=(self.width // 2, self.height // 3))
        screen.blit(text_surface, text_rect)

        options = [
            "Press 3 for Best of 3",
            "Press 5 for Best of 5",
            "Press 7 for Best of 7",
            "Press ESC to Exit"
        ]
        for i, opt in enumerate(options):
            opt_surface = self.font.render(opt, True, (200, 200, 200))
            opt_rect = opt_surface.get_rect(center=(self.width // 2, self.height // 2 + i * 40))
            screen.blit(opt_surface, opt_rect)

        pygame.display.flip()

        # Wait for user input
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_3:
                        self.best_of = 3
                        waiting = False
                    elif event.key == pygame.K_5:
                        self.best_of = 5
                        waiting = False
                    elif event.key == pygame.K_7:
                        self.best_of = 7
                        waiting = False
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()

            pygame.time.wait(100)

        # Reset match
        self.player_round_wins = 0
        self.ai_round_wins = 0
        self.player_score = 0
        self.ai_score = 0
        self.ball.reset()
        self.ball.x = self.width // 2
        self.ball.y = self.height // 2
        self.ball.velocity_x = 5 if self.ball.velocity_x >= 0 else -5
        self.ball.velocity_y = random.choice([-3, 3])


    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-10, self.height)
        if keys[pygame.K_s]:
            self.player.move(10, self.height)


    def update(self):
        old_vx, old_vy = self.ball.velocity_x, self.ball.velocity_y
        self.ball.move()
        self.ball.check_collision(self.player, self.ai)

        if self.ball.velocity_y != old_vy and self.sound_wall:
            self.sound_wall.play()
        if self.ball.velocity_x != old_vx and self.sound_paddle:
            self.sound_paddle.play()

        # Scoring logic
        if self.ball.x <= 0:
            self.ai_score += 1
            if self.sound_score:
                self.sound_score.play()
            self.ball.reset()
        elif self.ball.x >= self.width:
            self.player_score += 1
            if self.sound_score:
                self.sound_score.play()
            self.ball.reset()

        self.ai.auto_track(self.ball, self.height)

        # --- Round check ---
        self.check_round_winner(pygame.display.get_surface())


    def render(self, screen):
        pygame.draw.rect(screen, WHITE, self.player.rect())
        pygame.draw.rect(screen, WHITE, self.ai.rect())
        pygame.draw.ellipse(screen, WHITE, self.ball.rect())
        pygame.draw.aaline(screen, WHITE, (self.width // 2, 0), (self.width // 2, self.height))

        # Show points + rounds
        player_text = self.font.render(f"{self.player_score}", True, WHITE)
        ai_text = self.font.render(f"{self.ai_score}", True, WHITE)
        screen.blit(player_text, (self.width // 4, 20))
        screen.blit(ai_text, (self.width * 3 // 4, 20))

        # Show round wins
        round_text = self.font.render(
            f"Rounds: Player {self.player_round_wins} - {self.ai_round_wins} AI", True, WHITE
        )
        screen.blit(round_text, (self.width // 2 - 150, 60))
