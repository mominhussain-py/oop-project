import pygame
import settings
import random

from entities.player import Player
from entities.zombie import Zombie, FastZombie, TankZombie, DogZombie
from entities.bullet import Bullet
from entities.weapon import Weapon

# =====================================================
# INITIALIZE PYGAME
# =====================================================
pygame.init()

# =====================================================
# BACKGROUND
# =====================================================
background = pygame.image.load("assets/background.png")

background = pygame.transform.scale(
    background,
    (settings.WIDTH, settings.HEIGHT)
)

# Dark overlay for atmosphere + flashlight
dark_overlay = pygame.Surface(
    (settings.WIDTH, settings.HEIGHT),
    pygame.SRCALPHA
)

dark_overlay.fill((0, 0, 0, 180))

flashlight_radius = 180

# =====================================================
# SCREEN
# =====================================================
screen = pygame.display.set_mode(
    (settings.WIDTH, settings.HEIGHT)
)

pygame.display.set_caption("Zombie Survival Arena")

# Hide default mouse cursor
pygame.mouse.set_visible(False)

clock = pygame.time.Clock()

# =====================================================
# PLAYER
# =====================================================
player = Player(400, 300)

# =====================================================
# GAME OBJECTS
# =====================================================
zombies = []
bullets = []

# =====================================================
# UI
# =====================================================
font = pygame.font.SysFont(None, 36)

crosshair_size = 15

# =====================================================
# GAME STATE
# =====================================================
game_state = "MENU"

# =====================================================
# SCORE
# =====================================================
score = 0

# =====================================================
# WAVE SYSTEM
# =====================================================
wave = 1

zombies_spawned = 0
zombies_to_spawn = 5

spawn_delay = 120
spawn_timer = 0

zombie_speed = 2

# =====================================================
# WEAPONS
# =====================================================
pistol = Weapon("Pistol", damage=20, fire_rate=15)

shotgun = Weapon("Shotgun", damage=40, fire_rate=40)

ak47 = Weapon("AK-47", damage=30, fire_rate=5)

current_weapon = pistol

shoot_cooldown = 0

# =====================================================
# AMMO SYSTEM
# =====================================================
ammo = {
    "Pistol": 12,
    "Shotgun": 5,
    "AK-47": 30
}

max_ammo = {
    "Pistol": 12,
    "Shotgun": 5,
    "AK-47": 30
}


# =====================================================
# SPAWN ZOMBIES FROM SCREEN EDGES
# =====================================================
def spawn_zombie():

    global zombies_spawned

    side = random.randint(1, 4)

    # ================= TOP =================
    if side == 1:

        x = random.randint(0, settings.WIDTH)
        y = -50

    # ================= BOTTOM =================
    elif side == 2:

        x = random.randint(0, settings.WIDTH)
        y = settings.HEIGHT + 50

    # ================= LEFT =================
    elif side == 3:

        x = -50
        y = random.randint(0, settings.HEIGHT)

    # ================= RIGHT =================
    else:

        x = settings.WIDTH + 50
        y = random.randint(0, settings.HEIGHT)

    # ==================================================
    # ENEMY TYPES UNLOCK AS WAVES PROGRESS
    # ==================================================

    if wave < 3:

        r = random.randint(1, 100)

        if r <= 70:
            zombie = Zombie(x, y)
        else:
            zombie = FastZombie(x, y)

    else:

        r = random.randint(1, 100)

        if r <= 35:
            zombie = Zombie(x, y)

        elif r <= 60:
            zombie = FastZombie(x, y)

        elif r <= 90:
            zombie = DogZombie(x, y)

        else:
            zombie = TankZombie(x, y)

    zombies.append(zombie)

    zombies_spawned += 1

# =====================================================
# RESET GAME
# =====================================================
def reset_game():

    global zombies
    global bullets
    global score
    global wave
    global zombies_spawned
    global zombies_to_spawn
    global spawn_delay
    global zombie_speed
    global shoot_cooldown
    global ammo

    zombies = []
    bullets = []

    score = 0

    wave = 1

    zombies_spawned = 0
    zombies_to_spawn = 5

    spawn_delay = 120

    zombie_speed = 2

    shoot_cooldown = 0

    ammo = {
        "Pistol": 12,
        "Shotgun": 5,
        "AK-47": 30
    }

    player.health = 100

    return "PLAYING"


# =====================================================
# DRAW MENU
# =====================================================
def draw_menu():

    screen.blit(background, (0, 0))

    # Dark overlay
    overlay = pygame.Surface(
        (settings.WIDTH, settings.HEIGHT),
        pygame.SRCALPHA
    )

    overlay.fill((0, 0, 0, 190))

    screen.blit(overlay, (0, 0))

    # Fonts
    title_font = pygame.font.SysFont("impact", 85)
    subtitle_font = pygame.font.SysFont("arial", 34)
    small_font = pygame.font.SysFont("arial", 22)

    # =================================================
    # TITLE
    # =================================================
    title = title_font.render(
        "ZOMBIE SURVIVAL",
        True,
        (0, 255, 100)
    )

    arena = title_font.render(
        "ARENA",
        True,
        (255, 50, 50)
    )

    screen.blit(
        title,
        (
            settings.WIDTH//2 - title.get_width()//2,
            70
        )
    )

    screen.blit(
        arena,
        (
            settings.WIDTH//2 - arena.get_width()//2,
            160
        )
    )

    # =================================================
    # START TEXT
    # =================================================
    start = subtitle_font.render(
        "PRESS ENTER TO START",
        True,
        (255, 255, 255)
    )

    screen.blit(
        start,
        (
            settings.WIDTH//2 - start.get_width()//2,
            280
        )
    )

    # =================================================
    # CONTROLS BOX
    # =================================================
    box_width = 420
    box_height = 140

    box_x = settings.WIDTH//2 - box_width//2
    box_y = 350

    pygame.draw.rect(
        screen,
        (35, 35, 35),
        (box_x, box_y, box_width, box_height),
        border_radius=12
    )

    controls = [
        "W A S D   - Move",
        "Mouse     - Aim / Shoot",
        "1 / 2 / 3 - Switch Weapons",
        "R         - Reload"
    ]

    y = box_y + 15

    for text in controls:

        line = small_font.render(
            text,
            True,
            (230, 230, 230)
        )

        screen.blit(
            line,
            (
                box_x + 30,
                y
            )
        )

        y += 28

    # =================================================
    # TEAM MEMBERS
    # =================================================
    team_font = pygame.font.SysFont("arial", 18)

    credits = [
        "Created By",
        "Momin Hussain",
        "Mohammad Shoaib",
        "Mohammad Arsal Sohail",
        "Mohammad Ashhal Rizvi",
        "Mohammad Ali"
    ]

    y = 520

    for member in credits:

        text = team_font.render(
            member,
            True,
            (190, 190, 190)
        )

        screen.blit(
            text,
            (
                settings.WIDTH//2 - text.get_width()//2,
                y
            )
        )

        y += 18

    # =================================================
    # VERSION
    # =================================================
    version = team_font.render(
        "ZAB-e-Fest 2026 Edition",
        True,
        (150, 150, 150)
    )

    screen.blit(
        version,
        (
            settings.WIDTH - version.get_width() - 15,
            settings.HEIGHT - 25
        )
    )


# =====================================================
# DRAW GAME OVER
# =====================================================
def draw_game_over():

    screen.blit(background, (0, 0))

    # Red overlay
    overlay = pygame.Surface(
        (settings.WIDTH, settings.HEIGHT),
        pygame.SRCALPHA
    )

    overlay.fill((120, 0, 0, 170))

    screen.blit(overlay, (0, 0))

    # Fonts
    title_font = pygame.font.SysFont("impact", 90)
    score_font = pygame.font.SysFont("arial", 36)
    button_font = pygame.font.SysFont("arial", 28)

    # =================================================
    # TITLE
    # =================================================
    game_over_text = title_font.render(
        "GAME OVER",
        True,
        (255, 60, 60)
    )

    screen.blit(
        game_over_text,
        (
            settings.WIDTH//2
            - game_over_text.get_width()//2,
            80
        )
    )

    # =================================================
    # SCORE CARD
    # =================================================
    card_width = 420
    card_height = 180

    card_x = settings.WIDTH//2 - card_width//2
    card_y = 230

    pygame.draw.rect(
        screen,
        (25, 25, 25),
        (
            card_x,
            card_y,
            card_width,
            card_height
        ),
        border_radius=15
    )

    pygame.draw.rect(
        screen,
        (70, 70, 70),
        (
            card_x,
            card_y,
            card_width,
            card_height
        ),
        2,
        border_radius=15
    )

    # Final Score
    final_score = score_font.render(
        f"FINAL SCORE : {score}",
        True,
        (255, 255, 255)
    )

    screen.blit(
        final_score,
        (
            settings.WIDTH//2
            - final_score.get_width()//2,
            card_y + 45
        )
    )

    # Wave Reached
    wave_text = score_font.render(
        f"WAVE REACHED : {wave}",
        True,
        (255, 255, 0)
    )

    screen.blit(
        wave_text,
        (
            settings.WIDTH//2
            - wave_text.get_width()//2,
            card_y + 100
        )
    )

    # =================================================
    # RESTART BUTTON
    # =================================================
    button_width = 360
    button_height = 70

    button_x = settings.WIDTH//2 - button_width//2
    button_y = 460

    pygame.draw.rect(
        screen,
        (0, 170, 0),
        (
            button_x,
            button_y,
            button_width,
            button_height
        ),
        border_radius=12
    )

    restart = button_font.render(
        "PRESS R TO RESTART",
        True,
        (255, 255, 255)
    )

    screen.blit(
        restart,
        (
            settings.WIDTH//2
            - restart.get_width()//2,
            button_y + 20
        )
    )

    # =================================================
    # SMALL TEXT
    # =================================================
    tip_font = pygame.font.SysFont("arial", 18)

    tip = tip_font.render(
        "Thanks for playing!",
        True,
        (220, 220, 220)
    )

    screen.blit(
        tip,
        (
            settings.WIDTH//2
            - tip.get_width()//2,
            560
        )
    )

# =====================================================
# PLAYER HEALTH BAR
# =====================================================
def draw_health_bar():

    # Background
    pygame.draw.rect(
        screen,
        (255, 0, 0),
        (20, 20, 200, 25)
    )

    # Current health
    current_health_width = (
        player.health / 100
    ) * 200

    pygame.draw.rect(
        screen,
        (0, 255, 0),
        (20, 20, current_health_width, 25)
    )

    hp_text = font.render(
        f"{player.health}/100",
        True,
        (255, 255, 255)
    )

    screen.blit(hp_text, (80, 18))


# =====================================================
# MAIN LOOP
# =====================================================
running = True

while running:

    clock.tick(settings.FPS)

    # Weapon fire cooldown
    if shoot_cooldown > 0:
        shoot_cooldown -= 1

    # =================================================
    # EVENTS
    # =================================================
    for event in pygame.event.get():

        # CLOSE GAME
        if event.type == pygame.QUIT:
            running = False

        # =============================================
        # KEYBOARD INPUT
        # =============================================
        if event.type == pygame.KEYDOWN:

            # MENU
            if game_state == "MENU":

                if event.key == pygame.K_RETURN:
                    game_state = "PLAYING"

            # GAME OVER
            elif game_state == "GAME_OVER":

                if event.key == pygame.K_r:
                    game_state = reset_game()

            # GAMEPLAY
            elif game_state == "PLAYING":

                # WEAPON SWITCHING
                if event.key == pygame.K_1:
                    current_weapon = pistol

                if event.key == pygame.K_2:
                    current_weapon = shotgun

                if event.key == pygame.K_3:
                    current_weapon = ak47

                # RELOAD
                if event.key == pygame.K_r:
                    ammo[current_weapon.name] = (
                        max_ammo[current_weapon.name]
                    )

        # =============================================
        # MOUSE SHOOTING
        # =============================================
        if (
            event.type == pygame.MOUSEBUTTONDOWN
            and game_state == "PLAYING"
        ):

            if (
                event.button == 1
                and shoot_cooldown == 0
                and ammo[current_weapon.name] > 0
            ):

                mouse_x, mouse_y = pygame.mouse.get_pos()

                # Direction vector
                dx = mouse_x - player.x
                dy = mouse_y - player.y

                length = (dx**2 + dy**2) ** 0.5

                if length != 0:
                    dx /= length
                    dy /= length

                # =====================================
                # PISTOL
                # =====================================
                if current_weapon.name == "Pistol":

                    bullets.append(
                        Bullet(
                            player.x + 20,
                            player.y + 20,
                            (dx, dy),
                            current_weapon.damage
                        )
                    )

                # =====================================
                # SHOTGUN
                # =====================================
                elif current_weapon.name == "Shotgun":

                    spread = 0.25

                    bullets.append(
                        Bullet(
                            player.x + 20,
                            player.y + 20,
                            (dx, dy),
                            current_weapon.damage
                        )
                    )

                    bullets.append(
                        Bullet(
                            player.x + 20,
                            player.y + 20,
                            (dx + spread, dy),
                            current_weapon.damage
                        )
                    )

                    bullets.append(
                        Bullet(
                            player.x + 20,
                            player.y + 20,
                            (dx - spread, dy),
                            current_weapon.damage
                        )
                    )

                # =====================================
                # AK47
                # =====================================
                elif current_weapon.name == "AK-47":

                    bullets.append(
                        Bullet(
                            player.x + 20,
                            player.y + 20,
                            (dx, dy),
                            current_weapon.damage
                        )
                    )

                ammo[current_weapon.name] -= 1

                shoot_cooldown = current_weapon.fire_rate

    # =================================================
    # PLAYER MOVEMENT
    # =================================================
    keys = pygame.key.get_pressed()

    # =================================================
    # GAMEPLAY LOGIC
    # =================================================
    if game_state == "PLAYING":

        player.move(keys)

        # Rotate toward mouse
        player.rotate_towards_mouse()

        # =============================================
        # SPAWN ZOMBIES
        # =============================================
        spawn_timer += 1

        if (
            spawn_timer > spawn_delay
            and zombies_spawned < zombies_to_spawn
        ):

            spawn_zombie()

            spawn_timer = 0

        # =============================================
        # ZOMBIE AI
        # =============================================
        for zombie in zombies:
            zombie.follow_player(player)

        # =============================================
        # BULLET MOVEMENT
        # =============================================
        for bullet in bullets:
            bullet.update()

        # =============================================
        # BULLET-ZOMBIE COLLISION
        # =============================================
        for bullet in bullets[:]:

            for zombie in zombies[:]:

                if (
                    bullet.x > zombie.x
                    and bullet.x < zombie.x + zombie.width
                    and bullet.y > zombie.y
                    and bullet.y < zombie.y + zombie.height
                ):

                    zombie.take_damage(bullet.damage)

                    if bullet in bullets:
                        bullets.remove(bullet)

                    # Zombie dies
                    if zombie.health <= 0:

                        if zombie in zombies:
                            zombies.remove(zombie)

                        score += 1

                    break

        # =============================================
        # REMOVE OFFSCREEN BULLETS
        # =============================================
        for bullet in bullets[:]:

            if (
                bullet.x < 0
                or bullet.x > settings.WIDTH
                or bullet.y < 0
                or bullet.y > settings.HEIGHT
            ):

                bullets.remove(bullet)

        # =============================================
        # PLAYER DAMAGE
        # =============================================
        for zombie in zombies:

            if (
                zombie.x < player.x + player.width
                and zombie.x + zombie.width > player.x
                and zombie.y < player.y + player.height
                and zombie.y + zombie.height > player.y
            ):

                player.take_damage(zombie.damage)

        # =============================================
        # GAME OVER
        # =============================================
        if player.health <= 0:
            game_state = "GAME_OVER"

        # =============================================
        # NEXT WAVE
        # =============================================
        if (
            zombies_spawned == zombies_to_spawn
            and len(zombies) == 0
        ):

            wave += 1

            zombies_spawned = 0

            zombies_to_spawn += 3

            zombie_speed += 0.5

            spawn_delay = max(
                30,
                spawn_delay - 10
            )

    # =================================================
    # DRAW SECTION
    # =================================================

    # MENU
    if game_state == "MENU":

        draw_menu()

    # GAMEPLAY
    elif game_state == "PLAYING":

        # =============================================
        # DRAW BACKGROUND
        # =============================================
        screen.blit(background, (0, 0))

        # =============================================
        # DRAW OBJECTS
        # =============================================
        player.draw(screen)

        for zombie in zombies:
            zombie.draw(screen)

        for bullet in bullets:
            bullet.draw(screen)

        # =============================================
        # FLASHLIGHT EFFECT
        # =============================================
        flashlight = dark_overlay.copy()

        pygame.draw.circle(
            flashlight,
            (0, 0, 0, 0),
            (
                int(player.x + player.width // 2),
                int(player.y + player.height // 2)
            ),
            flashlight_radius
        )

        screen.blit(flashlight, (0, 0))

        # =============================================
        # HUD
        # =============================================
        draw_health_bar()

        # Score
        score_text = font.render(
            f"Score: {score}",
            True,
            (255, 255, 255)
        )

        screen.blit(score_text, (20, 60))

        # Wave
        wave_text = font.render(
            f"Wave: {wave}",
            True,
            (255, 255, 0)
        )

        screen.blit(wave_text, (20, 100))

        # Weapon
        weapon_text = font.render(
            f"Weapon: {current_weapon.name}",
            True,
            (255, 255, 255)
        )

        screen.blit(weapon_text, (560, 20))

        # Ammo
        ammo_text = font.render(
            f"Ammo: "
            f"{ammo[current_weapon.name]}"
            f"/{max_ammo[current_weapon.name]}",
            True,
            (255, 255, 255)
        )

        screen.blit(ammo_text, (560, 60))

        # =============================================
        # CROSSHAIR
        # =============================================
        mouse_x, mouse_y = pygame.mouse.get_pos()

        pygame.draw.line(
            screen,
            (255, 0, 0),
            (mouse_x - crosshair_size, mouse_y),
            (mouse_x + crosshair_size, mouse_y),
            2
        )

        pygame.draw.line(
            screen,
            (255, 0, 0),
            (mouse_x, mouse_y - crosshair_size),
            (mouse_x, mouse_y + crosshair_size),
            2
        )

    # GAME OVER
    elif game_state == "GAME_OVER":

        draw_game_over()

    # =================================================
    # UPDATE DISPLAY
    # =================================================
    pygame.display.update()

pygame.quit()