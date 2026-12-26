import pygame
from bug import Bug
from search import find_matches

class Hunter:
    def __init__(self, word, x, y, color):
        self.word = word
        self.bug = Bug(x, y, color)
        self.boxes = []
        self.found = []
        self.current = 0
        self.results = []
        self.page = 0

    def load(self, doc, page_number):
        self.boxes = find_matches(doc, page_number, self.word)
        self.found = []
        self.current = 0
        self.page = page_number

    def update(self):
        if self.current < len(self.boxes):
            if self.bug.move(self.boxes[self.current].center):
                self.found.append(self.boxes[self.current])
                self.results.append({"word": self.word, "page": self.page + 1})
                self.current += 1

    def is_done(self):
        return self.current >= len(self.boxes)

    def draw(self, screen):
        for box in self.found:
            pygame.draw.rect(screen, self.bug.color, box, 2)
        self.bug.draw(screen)