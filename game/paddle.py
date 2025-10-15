import pygame
import random

class Paddle:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.speed = 7

    def move(self, dy, screen_height):
        self.y += dy
        self.y = max(0, min(self.y, screen_height - self.height))

    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def auto_track(self, ball, screen_height):
        # Introduce reaction delay and imperfect tracking
        reaction_zone = random.randint(50, 100)  # AI may react slightly above/below target
        target_y = ball.y + reaction_zone

        # Only move if the ball is heading towards the AI
        if ball.velocity_x > 0:
            if target_y < self.y + self.height // 2:
                self.move(-self.speed, screen_height)
            elif target_y > self.y + self.height // 2:
                self.move(self.speed, screen_height)

