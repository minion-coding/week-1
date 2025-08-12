import sys

import pygame
from settings import Settings
from ship import Ship


class AlienInvasion:
    """overall class to manage"""

    def __init__(self):
        """constructor"""
        pygame.init()
        self.settings = Settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        pygame.display.set_caption("Alien_invasion")

        # make a instance of ship
        self.ship = Ship(self)

    def _check_event(self):
        """check the which event is happen"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    self.ship.moving_right = True
                elif event.key == pygame.K_LEFT:
                    self.ship.moving_left = True
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_RIGHT:
                    self.ship.moving_right = False
                elif event.key == pygame.K_LEFT:
                    self.ship.moving_left = False

    def _update_screen(self):
        """update the screen"""
        self.screen.fill(self.settings.bg_color)
        self.ship.blitme()
        pygame.display.flip()

    def run_game(self):

        while True:
            # watch for keyboard and
            self._check_event()
            self.ship.update()
            self._update_screen()



if __name__ == "__main__":
    # Make a game instance
    ai = AlienInvasion()
    ai.run_game()
