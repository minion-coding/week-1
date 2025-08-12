import pygame


class Ship:
    """A class manage the ship"""

    def __init__(self, ai_game):
        """Initialize the ship and it's starting position"""
        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()

        # Load the image and get it's rect
        self.image = pygame.image.load("images/ship.bmp")
        self.rect = self.image.get_rect()

        # start the each new ship at the middle of the screen bottom
        self.rect.midbottom = self.screen_rect.midbottom

        # Movement flag
        self.moving_right = False
        self.moving_left = False

    def update(self):
        """update the ship's position and status"""
        if self.moving_left:
            self.rect.x -= 1
        elif self.moving_right:
            self.rect.x += 1

    def blitme(self):
        """Draw ship at the current position"""
        self.screen.blit(self.image, self.rect)
