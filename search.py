import pygame
import pymupdf

DPI = 70
scale = DPI / 72

def load_page(doc, n):
    page = doc[n]
    pix = page.get_pixmap(dpi = DPI)
    return pygame.image.frombytes(pix.samples, (pix.width, pix.height), "RGB")

def find_matches(doc, n, word):
    page = doc[n]
    boxes = []
    for r in page.search_for("timber"):
        boxes.append(pygame.Rect(r.x0 * scale, r.y0 * scale,
                                 r.width * scale, r.height * scale))
    return boxes