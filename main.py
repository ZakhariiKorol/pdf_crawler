import pygame
import pymupdf
from search import load_page, find_matches
from bug import Bug
from hunter import Hunter
import sys

page_number = 0

WORDS = ["timber", "panorama"]
COLORS = [(220, 40, 40), (40, 80, 220)]

if len(sys.argv) < 2:
    print("Usage: python main.py file.pdf")
    raise SystemExit

path = sys.argv[1]
doc = pymupdf.open(path)
img = load_page(doc, page_number)

pygame.init()
screen = pygame.display.set_mode(img.get_size())
clock = pygame.time.Clock()

hunters = []
for i in range(len(WORDS)):
    h = Hunter(WORDS[i], i * 150, 0, COLORS[i])
    h.load(doc, page_number)
    hunters.append(h)

running = True
while running:
    for e in pygame.event.get():
        if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
            running = False

    for h in hunters:
        h.update()
                
    if all(h.is_done() for h in hunters) and page_number + 1 < len(doc):
        page_number += 1
        img = load_page(doc, page_number)
        for h in hunters:
            h.load(doc, page_number)

    screen.blit(img, (0,0))
    for h in hunters:
        h.draw(screen)

    pygame.display.flip()
    clock.tick(60)