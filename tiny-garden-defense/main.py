import random
import sys
import pygame

WIDTH, HEIGHT = 800, 500
ROWS, COLS = 4, 6
LEFT, TOP, TILE_W, TILE_H = 80, 100, 100, 80
COST = 50

def draw_sprout(surface, x, y):
    # Original pixel-style sprout drawn from simple blocks.
    pygame.draw.rect(surface, (57, 115, 68), (x-14, y+12, 28, 7))
    pygame.draw.rect(surface, (60, 145, 76), (x-3, y-3, 6, 17))
    pygame.draw.rect(surface, (93, 205, 110), (x-15, y-17, 14, 12))
    pygame.draw.rect(surface, (93, 205, 110), (x+1, y-17, 14, 12))
    pygame.draw.rect(surface, (250, 220, 120), (x-5, y-12, 10, 10))
    pygame.draw.rect(surface, (38, 64, 48), (x-2, y-9, 2, 2))
    pygame.draw.rect(surface, (38, 64, 48), (x+2, y-9, 2, 2))

def draw_bug(surface, x, y):
    pygame.draw.rect(surface, (53, 42, 58), (x-14, y+12, 9, 5))
    pygame.draw.rect(surface, (53, 42, 58), (x+5, y+12, 9, 5))
    pygame.draw.rect(surface, (230, 125, 82), (x-14, y-6, 28, 19))
    pygame.draw.rect(surface, (245, 183, 117), (x-10, y-14, 20, 10))
    pygame.draw.rect(surface, (45, 48, 61), (x-6, y-11, 3, 3))
    pygame.draw.rect(surface, (45, 48, 61), (x+4, y-11, 3, 3))

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Joven's Tiny Garden Defense")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 28)
    small = pygame.font.Font(None, 21)
    # Draw at half resolution and enlarge with nearest-neighbor scaling.
    art = pygame.Surface((WIDTH//2, HEIGHT//2))
    plants, bugs, seeds = [], [], []
    sun, hearts = 100, 5
    elapsed = spawn = sun_clock = 0.0
    ended = False
    victory = False

    while True:
        dt = min(clock.tick(60)/1000, .05)
        elapsed += dt
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r and ended:
                return main()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and not ended:
                mx, my = event.pos
                if LEFT <= mx < LEFT+COLS*TILE_W and TOP <= my < TOP+ROWS*TILE_H:
                    col, row = (mx-LEFT)//TILE_W, (my-TOP)//TILE_H
                    if sun >= COST and not any(p==(col,row) for p in plants):
                        plants.append((col,row,0.0))
                        sun -= COST

        if not ended:
            spawn += dt
            sun_clock += dt
            if sun_clock >= 4:
                sun += 20
                sun_clock = 0
            if spawn >= max(1.8, 4.5-elapsed*.025) and elapsed < 90:
                bugs.append([random.randrange(ROWS), float(WIDTH-20), 3])
                spawn = 0

            new_plants = []
            for col, row, cooldown in plants:
                cooldown -= dt
                target = any(b[0] == row and b[1] > LEFT+col*TILE_W for b in bugs)
                if target and cooldown <= 0:
                    seeds.append([row, LEFT+col*TILE_W+TILE_W-15, TOP+row*TILE_H+40])
                    cooldown = 1
                new_plants.append((col,row,cooldown))
            plants = new_plants

            for seed in seeds[:]:
                seed[1] += 250*dt
                hit = next((b for b in bugs if b[0]==seed[0] and abs(b[1]-seed[1])<18), None)
                if hit:
                    hit[2] -= 1
                    seeds.remove(seed)
                    if hit[2] <= 0:
                        bugs.remove(hit)
                        sun += 15
                elif seed[1] > WIDTH:
                    seeds.remove(seed)
            for bug in bugs[:]:
                bug[1] -= 24*dt
                if bug[1] < LEFT-12:
                    bugs.remove(bug)
                    hearts -= 1
                    if hearts <= 0:
                        ended = True
            if elapsed >= 90 and not bugs:
                ended, victory = True, True

        art.fill((36,42,63))
        art.blit(font.render("JOVEN'S TINY GARDEN DEFENSE", True, (246,235,190)), (12,10))
        art.blit(small.render(f"Sun: {sun}   Garden hearts: {hearts}   Click a tile to plant (50 sun)", True, (240,240,225)), (12,34))
        for row in range(ROWS):
            for col in range(COLS):
                x,y=(LEFT+col*TILE_W)//2,(TOP+row*TILE_H)//2
                color=(78,126,82) if (row+col)%2==0 else (70,115,77)
                pygame.draw.rect(art,color,(x,y,TILE_W//2,TILE_H//2))
                pygame.draw.rect(art,(49,83,62),(x,y,TILE_W//2,TILE_H//2),1)
        for col,row,_ in plants:
            draw_sprout(art,(LEFT+col*TILE_W+TILE_W//2)//2,(TOP+row*TILE_H+TILE_H//2)//2)
        for row,x,y in seeds:
            pygame.draw.rect(art,(255,230,115),(int(x/2),int(y/2),4,4))
        for row,x,hp in bugs:
            draw_bug(art,int(x/2),(TOP+row*TILE_H+TILE_H//2)//2)
        if ended:
            overlay=pygame.Surface(art.get_size(),pygame.SRCALPHA)
            overlay.fill((15,20,30,190))
            art.blit(overlay,(0,0))
            msg="Garden saved! Nice work!" if victory else "The bugs reached the garden!"
            label=font.render(msg,True,(255,239,170))
            hint=small.render("Press R to play again, or close the window to quit.",True,(245,245,235))
            art.blit(label,label.get_rect(center=(WIDTH//4,HEIGHT//4-8)))
            art.blit(hint,hint.get_rect(center=(WIDTH//4,HEIGHT//4+16)))
        pygame.transform.scale(art,(WIDTH,HEIGHT),screen)
        pygame.display.flip()

if __name__ == "__main__":
    main()
