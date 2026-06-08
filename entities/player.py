import pygame
from entities.game_object import GameObject
import settings
import math


class Player(GameObject):

    def __init__(self, x, y):

        super().__init__(x, y)

        self.width = 50
        self.height = 50

        self.speed = settings.PLAYER_SPEED

        self.health = 100

        # original sprite
        self.original_image = pygame.image.load("assets/player.png")

        self.original_image = pygame.transform.scale(
            self.original_image,
            (self.width, self.height)
        )

        self.image = self.original_image

        self.angle = 0

    def move(self, keys):

        if keys[pygame.K_w]:
            self.y -= self.speed

        if keys[pygame.K_s]:
            self.y += self.speed

        if keys[pygame.K_a]:
            self.x -= self.speed

        if keys[pygame.K_d]:
            self.x += self.speed

    def rotate_towards_mouse(self):

        mouse_x, mouse_y = pygame.mouse.get_pos()

        rel_x = mouse_x - self.x
        rel_y = mouse_y - self.y

        self.angle = math.degrees(
            math.atan2(-rel_y, rel_x)
        )

        self.image = pygame.transform.rotate(
            self.original_image,
            self.angle
        )

    def take_damage(self, dmg):

        self.health -= dmg

    def draw(self, screen):

        rotated_rect = self.image.get_rect(
            center=(self.x + self.width // 2,
                    self.y + self.height // 2)
        )

        screen.blit(self.image, rotated_rect.topleft)