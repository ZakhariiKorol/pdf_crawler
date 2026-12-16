import math
import pygame

class Bug:
    SPEED = 3
    LEGS = 6
    REACH = 35
    STEP_DIST = 25

    def __init__(self, x, y, color=(30, 40, 50)):
        self.color = color
        self.pos = [float(x), float(y)]
        self.feet = [self.rest_point(i) for i in range(self.LEGS)]
        self.targets = [None] * self.LEGS
        self.stepping = [False] * self.LEGS

    def rest_point(self, i):
        angle = i * (2 * math.pi / self.LEGS)
        return [self.pos[0] + math.cos(angle) * self.REACH,
                self.pos[1] + math.sin(angle) * self.REACH]

    def move(self, target):
        dx = target[0] - self.pos[0]
        dy = target[1] - self.pos[1]
        dist = math.hypot(dx, dy)
        vx = 0
        vy = 0
        if dist > 5:
            vx += dx / dist * self.SPEED
            vy += dy / dist * self.SPEED
            self.pos[0] += vx
            self.pos[1] += vy
            # ???
        
        for i in range(self.LEGS):
            rest = self.rest_point(i)
            if self.stepping[i]:
                self.feet[i][0] += (self.targets[i][0] - self.feet[i][0]) * 0.3
                self.feet[i][1] += (self.targets[i][1] - self.feet[i][1]) * 0.3
                if math.hypot(self.targets[i][0] - self.feet[i][0],
                              self.targets[i][1] - self.feet[i][1]) < 2:
                    self.stepping[i] = False
            else:
                gap = math.hypot(self.feet[i][0] - rest[0], self.feet[i][1] - rest[1])
                other_group_stepping = any(self.stepping[j] for j in range(self.LEGS)
                                           if j % 2 != i % 2)
                if gap > self.STEP_DIST and not other_group_stepping:
                    self.stepping[i] = True
                    self.targets[i] = [rest[0] + vx * 8, rest[1] + vy * 8]
        return dist <= 5
    def draw(self, screen):
        for i in range(self.LEGS):
            pygame.draw.line(screen, self.color, self.pos, self.feet[i], 3)
            pygame.draw.circle(screen, self.color, self.feet[i], 4)
        pygame.draw.circle(screen, self.color, self.pos, 15)