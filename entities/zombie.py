import pygame
from entities.game_object import GameObject


class Zombie(GameObject):

    def __init__(self, x, y):

        super().__init__(x, y)

        self.width = 45
        self.height = 45

        self.speed = 2
        self.damage = 10

        # ================= HEALTH =================
        self.max_health = 50
        self.health = self.max_health

        # ================= SPRITE =================
        self.image = pygame.image.load("assets/zombie.png")

        self.image = pygame.transform.scale(
            self.image,
            (self.width, self.height)
        )

    def follow_player(self, player):

        if player.x > self.x:
            self.x += self.speed
        else:
            self.x -= self.speed

        if player.y > self.y:
            self.y += self.speed
        else:
            self.y -= self.speed

    def take_damage(self, damage):

        self.health -= damage

    def draw_health_bar(self, screen):

        bar_width = self.width
        bar_height = 6

        health_ratio = self.health / self.max_health

        # red background
        pygame.draw.rect(
            screen,
            (255, 0, 0),
            (self.x, self.y - 10, bar_width, bar_height)
        )

        # green current health
        pygame.draw.rect(
            screen,
            (0, 255, 0),
            (
                self.x,
                self.y - 10,
                bar_width * health_ratio,
                bar_height
            )
        )

    def draw(self, screen):

        screen.blit(self.image, (self.x, self.y))

        self.draw_health_bar(screen)


# ================= FAST ZOMBIE =================
class FastZombie(Zombie):

    def __init__(self, x, y):

        super().__init__(x, y)

        self.speed = 4
        self.damage = 15

        self.max_health = 35
        self.health = self.max_health

        self.image = pygame.image.load(
            "assets/fast_zombie.png"
        )

        self.image = pygame.transform.scale(
            self.image,
            (self.width, self.height)
        )


# ================= TANK ZOMBIE =================
class TankZombie(Zombie):

    def __init__(self, x, y):

        super().__init__(x, y)

        self.width = 70
        self.height = 70

        self.speed = 1
        self.damage = 30

        self.max_health = 120
        self.health = self.max_health

        self.image = pygame.image.load(
            "assets/tank_zombie.png"
        )

        self.image = pygame.transform.scale(
            self.image,
            (self.width, self.height)
        )

# ================= DOG ZOMBIE =================
class DogZombie(Zombie):

    def __init__(self, x, y):

        super().__init__(x, y)

        self.width = 35
        self.height = 35

        self.speed = 3
        self.damage = 8

        self.max_health = 20
        self.health = self.max_health

        self.image = pygame.image.load(
            "assets/dog_zombie.png"
        )

        self.image = pygame.transform.scale(
            self.image,
            (self.width, self.height)
        )