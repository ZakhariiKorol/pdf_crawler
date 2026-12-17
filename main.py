import pygame
import pymupdf
from search import load_page, find_matches
from bug import Bug

WORD = "timber"
page_number = 0

doc = pymupdf.open("document.pdf")
img = load_page(doc, page_number)
boxes = find_matches(doc, page_number, WORD)

pygame.init()
screen = pygame.display.set_mode(img.get_size())
clock = pygame.time.Clock()

# crawl state
bug = Bug(0,0)
found = []
current = 0

running = True
while running:
    for e in pygame.event.get():
        if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
            running = False

    if current < len(boxes):
        if bug.move(boxes[current].center):
            found.append(boxes[current])
            current += 1
    elif page_number + 1 < len(doc):
        page_number += 1
        img = load_page(doc, page_number)
        boxes = find_matches(doc, page_number, WORD)
        found = []
        current = 0

    screen.blit(img, (0,0))
    for box in found:
        pygame.draw.rect(screen, (255, 0, 0), box, 2)
    bug.draw(screen)

    pygame.display.flip()
    clock.tick(60)