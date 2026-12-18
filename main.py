import pygame
import pymupdf
from search import load_page, find_matches
from bug import Bug

page_number = 0

WORDS = ["timber", "panorama"]
COLORS = [(220, 40, 40), (40, 80, 220)]

doc = pymupdf.open("document.pdf")
img = load_page(doc, page_number)

pygame.init()
screen = pygame.display.set_mode(img.get_size())
clock = pygame.time.Clock()

hunters = []
for i in range(len(WORDS)):
    hunters.append({
        "bug": Bug(i * 150, 0, COLORS[i]),
        "word": WORDS[i],
        "boxes": find_matches(doc, page_number, WORDS[i]),
        "found": [],
        "current": 0
    })

running = True
while running:
    for e in pygame.event.get():
        if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
            running = False

    for h in hunters:
        if h["current"] < len(h["boxes"]):
            if h["bug"].move(h["boxes"][h["current"]].center):
                h["found"].append(h["boxes"][h["current"]])
                h["current"] += 1
                
    all_done = all(h["current"] >= len(h["boxes"]) for h in hunters)
    if all_done and page_number + 1 < len(doc):
        page_number += 1
        img = load_page(doc, page_number)
        for h in hunters:
            h["boxes"] = find_matches(doc, page_number, h["word"])
            h["found"] = []
            h["current"] = 0

    screen.blit(img, (0,0))
    for h in hunters:
        for box in h["found"]:
            pygame.draw.rect(screen, h["bug"].color, box, 2)
        h["bug"].draw(screen)

    pygame.display.flip()
    clock.tick(60)