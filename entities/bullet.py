import pygame
from entities.game_object import GameObject


class Bullet(GameObject):

    def __init__(self, x, y, direction, damage):

        super().__init__(x, y)

        self.direction = direction
        self.damage = damage

        self.speed = 10

        self.width = 16
        self.height = 16

        self.image = pygame.image.load("assets/bullet.png")

        self.image = pygame.transform.scale(
            self.image,
            (self.width, self.height)
        )

    def update(self):

        self.x += self.direction[0] * self.speed
        self.y += self.direction[1] * self.speed

    def draw(self, screen):

        screen.blit(
            self.image,
            (self.x, self.y)
        )