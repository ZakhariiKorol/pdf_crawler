import pygame

DPI = 70
scale = DPI / 72

def load_page(doc, n):
    page = doc[n]
    pix = page.get_pixmap(dpi = DPI)
    return pygame.image.frombytes(pix.samples, (pix.width, pix.height), "RGB")

def find_matches(doc, n, word):
    page = doc[n]
    boxes = []
    for r in page.search_for(word):
        boxes.append(pygame.Rect(r.x0 * scale, r.y0 * scale,
                                 r.width * scale, r.height * scale))
    return boxes

def find_contexts(doc, n, boxes, around=5):
    page = doc[n]
    words = page.get_text("words")
    contexts = []
    for box in boxes:
        cx = box.centerx / scale
        cy = box.centery / scale
        text = ""
        for i, w in enumerate(words):
            if w[0] <= cx <= w[2] and w[1] <= cy <= w[3]:
                chunk = words[max(0, i - around): i + around + 1]
                text = " ".join(c[4] for c in chunk)
                break
        contexts.append(text)
    return contexts