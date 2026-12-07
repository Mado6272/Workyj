
import math
import sys
import pygame as game

game.init()

WIDTH = 800
HEIGHT = 600
TILE_SIZE = 40
FPS = 60

screen = game.display.set_mode((WIDTH, HEIGHT))
game.display.set_caption  ("Сбор сокровищ")
clock = game.time.Clock()

BLACK = (20, 20, 25)
WHITE = (255, 255, 255)
BLUE = (50, 100, 255)
GREEN = (50, 200, 70)
RED = (220, 40, 40)
YELLOW = (255, 220, 0)
GRAY = (100, 100, 100)
PURPLE = (150, 50, 200)

font = game.font.SysFont ("Arial", 30)
big_font = game.font.SysFont("Arial", 50)
small_font = game.font.SysFont("Arial", 22)

levels = [
    [
        "####################",
        "#P....C........LEEE#",
        "#LLLLLLLLLLl...L...#",
        "#.C....CCC.L....L..#",
        "#...C.CC..CL....L..#",
        "#C..C..C...L....L..#",
        "#.....LLLLLL....L..#",
        "#...C.L.........L..#",
        "#.........S.....L..#",
        "#LLLLLLLLLL.....L..#",
        "#C.CCC...CL.....L..#",
        "#LLLLL....L...SL...#",
        "#CCCC...S.L...LS...#",
        "#LLLLLC............#",
        "####################",
    ],
    [
        "####################",
        "#P..C....#....C...E#",
        "#..###...#...###...#",
        "#..C.....S.....C...#",
        "#..###.#####.###...#",
        "#......#...#.......#",
        "#LLLL..#...#..LLLLL#",
        "#......#...#.......#",
        "#..C...#####...C...#",
        "#..###...S...###...#",
        "#..C.....#.....C...#",
        "#........#.........#",
        "#..C..L.....L..C...#",
        "#..................#",
        "####################",
    ],
    [
        "####################",
        "#P.C..L......L..C.E#",
        "#..#..L..##..L..#..#",
        "#..#..S..##..S..#..#",
        "#..####..##..####..#",
        "#........C.........#",
        "#..LLLL..##..LLLL..#",
        "#........C.........#",
        "#..####..##..####..#",
        "#..C..S..##..S..C..#",
        "#..#..L..##..L..#..#",
        "#..C.....L......C..#",
        "#.....S.....S......#",
        "#..................#",
        "####################",
    ],
]

walls = []
coins = []
lava = []
swamp = []

player = game.Rect(40, 40, 32, 32)
exit_rect = game.Rect(0, 0, 40, 40)
player_start = player.copy()
coins_start = []

def load_level(index):
    global walls, coins, lava, swamp, player, exit_rect, player_start, coins_start, current_level

    if index < 0:
        index = 0
    elif index >= len(levels):
        index = len(levels) - 1
    current_level = index

    walls = []
    coins = []
    lava = []
    swamp = []
    player = game.Rect(40, 40, 32, 32)
    exit_rect = game.Rect(0, 0, 40, 40)

    tilemap = levels[current_level]
    for y in range(len(tilemap)):
        for x in range(len(tilemap[y])):
            tile = tilemap[y][x]
            rect = game.Rect(
                x * TILE_SIZE,
                y * TILE_SIZE,
                TILE_SIZE,
                TILE_SIZE,
            )

            if tile == "#":
                walls.append(rect)
            elif tile == "P":
                player.topleft = (x * TILE_SIZE + 4, y * TILE_SIZE + 4)
                player_start = player.copy()
            elif tile == "C":
                coins.append(rect)
            elif tile in ("L", "l"):
                lava.append(rect)
            elif tile == "S":
                swamp.append(rect)
            elif tile == "E":
                exit_rect = rect

    coins_start = [c.copy() for c in coins]

current_level = 0
load_level(current_level)

state = "menu"
speed = 5
win = False
running = True
frame = 0
look_x, look_y = 1, 0

while running:
    clock.tick(FPS)
    frame += 1

    for event in game.event.get():
        if event.type == game.QUIT:
            running = False
        if event.type == game.KEYDOWN:
            if state == "menu":
                if event.key in (game.K_RETURN, game.K_SPACE, game.K_1):
                    current_level = 0
                    load_level(current_level)
                    win = False
                    look_x, look_y = 1, 0
                    state = "playing"
                elif event.key == game.K_2:
                    
                    current_level = 1
                    load_level(current_level)
                    win = False
                    look_x, look_y = 1, 0
                    state = "playing"
                elif event.key == game.K_3:
                    current_level = 2
                    load_level(current_level)
                    win = False
                    look_x, look_y = 1, 0
                    state = "playing"

            elif state == "playing":
                if event.key == game.K_r:
                    player = player_start.copy()
                    coins = [c.copy() for c in coins_start]
                    win = False
                    look_x, look_y = 1, 0
                elif event.key == game.K_ESCAPE:
                    state = "menu"

            elif state == "level_done":
                if event.key in (game.K_RETURN, game.K_SPACE):
                    if current_level + 1 < len(levels):
                        current_level += 1
                        load_level(current_level)
                        win = False
                        look_x, look_y = 1, 0
                        state = "playing"
                    else:
                        win = True
                        state = "all_win"
                elif event.key == game.K_r:
                    load_level(current_level)
                    win = False
                    look_x, look_y = 1, 0
                    state = "playing"

            elif state == "all_win":
                if event.key in (game.K_r, game.K_RETURN, game.K_SPACE):
                    current_level = 0
                    load_level(current_level)
                    win = False
                    look_x, look_y = 1, 0
                    state = "playing"

    keys = game.key.get_pressed()

    if state == "playing" and not win:
        speed = 5
        for swamp_tile in swamp:
            if player.colliderect(swamp_tile):
                speed = 2

        nx = (1 if (keys[game.K_RIGHT] or keys[game.K_d]) else 0) - (
            1 if (keys[game.K_LEFT] or keys[game.K_a]) else 0
        )
        ny = (1 if (keys[game.K_DOWN] or keys[game.K_s]) else 0) - (
            1 if (keys[game.K_UP] or keys[game.K_w]) else 0
        )
        if nx != 0 or ny != 0:
            look_x, look_y = nx, ny

        old_x = player.x
        if keys[game.K_LEFT] or keys[game.K_a]:
            player.x -= speed
        if keys[game.K_RIGHT] or keys[game.K_d]:
            player.x += speed

        for wall in walls:
            if player.colliderect(wall):
                player.x = old_x

        old_y = player.y
        if keys[game.K_UP] or keys[game.K_w]:
            player.y -= speed
        if keys[game.K_DOWN] or keys[game.K_s]:
            player.y += speed

        for wall in walls:
            if player.colliderect(wall):
                player.y = old_y

        collected_coin = None
        for coin in coins:
            if player.colliderect(coin.inflate(-12, -12)):
                collected_coin = coin
                break

        if collected_coin is not None:
            coins.remove(collected_coin)

        for lava_tile in lava:
            if player.colliderect(lava_tile.inflate(-10, -10)):
                player.topleft = player_start.topleft
                break

        if player.colliderect(exit_rect) and len(coins) == 0:
            if current_level + 1 < len(levels):
                state = "level_done"
            else:
                win = True
                state = "all_win"

    screen.fill(BLACK)

    if state == "menu":
        title = big_font.render("СБОР СОКРОВИЩ", True, YELLOW)
        screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 120))

        start_txt = font.render("ENTER или SPACE для старта", True, WHITE)
        screen.blit(start_txt, (WIDTH // 2 - start_txt.get_width() // 2, 220))

        lvl_txt = small_font.render("Уровни 1 2 3   Меню ESC", True, (190, 200, 220))
        screen.blit(lvl_txt, (WIDTH // 2 - lvl_txt.get_width() // 2, 285))

    else:
        for wall in walls:
            
            game.draw.rect(screen, GRAY, wall)

        for swamp_tile in swamp:
            game.draw.rect(screen, (95, 175, 55), swamp_tile, border_radius=10)
            game.draw.rect(screen, (145, 225, 85), swamp_tile.inflate(-6, -6), border_radius=8)
            b1_x = swamp_tile.x + 11
            b1_y = swamp_tile.y + 13 + int(2 * math.sin(frame * 0.08 + swamp_tile.x))
            b2_x = swamp_tile.x + 27
            b2_y = swamp_tile.y + 25 + int(2 * math.cos(frame * 0.08 + swamp_tile.y))
            game.draw.circle(screen, (195, 250, 130), (b1_x, b1_y), 5)
            game.draw.circle(screen, (195, 250, 130), (b2_x, b2_y), 4)

        for lava_tile in lava:
            game.draw.rect(screen, (140, 20, 20), lava_tile, border_radius=4)
            wave_y = lava_tile.y + 8 + int(3 * math.sin(frame * 0.12 + lava_tile.x * 0.05))
            game.draw.rect(
                screen,
                (255, 90, 20),
                (lava_tile.x + 3, wave_y, lava_tile.width - 6, 12),
                border_radius=4,
            )
            bubble_x = lava_tile.x + 10 + ((lava_tile.x + frame) % (lava_tile.width - 20))
            bubble_y = lava_tile.y + 10 + int(4 * math.cos(frame * 0.15 + lava_tile.y))
            game.draw.circle(screen, (255, 210, 70), (bubble_x, bubble_y), 4)

        for coin in coins:
            bob = int(3 * math.sin(frame * 0.1 + coin.x * 0.08))
            cx, cy = coin.centerx, coin.centery + bob
            game.draw.circle(screen, (255, 215, 0), (cx, cy), 11)
            game.draw.circle(screen, (180, 120, 0), (cx, cy), 11, 2)
            game.draw.circle(screen, (255, 235, 90), (cx, cy), 7, 1)
            game.draw.circle(screen, (255, 255, 210), (cx - 4, cy - 4), 2)

        pole_x = exit_rect.x + 9
        pole_top = exit_rect.y + 5
        pole_bottom = exit_rect.bottom - 4
        wave_tip = int(2 * math.sin(frame * 0.15))
        game.draw.line(screen, (210, 215, 225), (pole_x, pole_top), (pole_x, pole_bottom), 4)
        game.draw.circle(screen, YELLOW, (pole_x, pole_top), 3)
        flag_color = GREEN if len(coins) == 0 else (110, 130, 115)
        flag_points = [
            (pole_x + 2, pole_top + 2),
            (exit_rect.right - 4, pole_top + 8 + wave_tip),
            (pole_x + 2, pole_top + 18),
        ]
        game.draw.polygon(screen, flag_color, flag_points)

        game.draw.rect(screen, (60, 140, 255), player, border_radius=7)
        game.draw.rect(screen, (170, 215, 255), player, 2, border_radius=7)

        eye_offset_x = look_x * 5
        eye_offset_y = look_y * 5
        left_eye = (player.centerx - 5 + eye_offset_x, player.centery - 2 + eye_offset_y)
        right_eye = (player.centerx + 5 + eye_offset_x, player.centery - 2 + eye_offset_y)

        game.draw.circle(screen, WHITE, left_eye, 4)
        game.draw.circle(screen, WHITE, right_eye, 4)
        game.draw.circle(screen, BLACK, (left_eye[0] + look_x, left_eye[1] + look_y), 2)
        game.draw.circle(screen, BLACK, (right_eye[0] + look_x, right_eye[1] + look_y), 2)

        score = font.render(
            "Уровень"
            + str(current_level + 1)
            + "/"
            + str(len(levels))
            + " Монеты "
            + str(len(coins_start) - len(coins))
            + "/"
            + str(len(coins_start)),
            True,
            WHITE,
        )
        screen.blit(score, (10, 10))

        if state == "level_done":
            text = big_font.render("УРОВЕНЬ ПРОЙДЕН", True, GREEN)
            screen.blit(text, (WIDTH // 2 - text.get_width() // 2, 220))
            text2 = font.render("ENTER для следующего уровня", True, WHITE)
            screen.blit(text2, (WIDTH // 2 - text2.get_width() // 2, 290))

        elif win or state == "all_win":
            text = big_font.render("ПОБЕДА", True, GREEN)
            screen.blit(text, (300, 250))
            text2 = font.render("Нажмите R для перезапуска", True, WHITE)
            screen.blit(text2, (230, 320))

    game.display.flip()

game.quit()
sys.exit()