import pygame, os, math
GROUND_Y = 600
class Wheel:
    def __init__(self, x, y):
        self.pos = pygame.Vector2(x, y)
        self.prev = pygame.Vector2(x, y)
        self.radius = 8

    def update(self, gravity, dt):
        vel = self.pos - self.prev
        vel.x = max(-10, min(vel.x, 10))
        vel *= 0.995
        self.prev = self.pos.copy()

        self.pos += vel
        self.pos.y += gravity * dt * dt

        if self.pos.y > GROUND_Y:
            self.pos.y = GROUND_Y

            self.prev.y = self.pos.y


class Player:

    def __init__(self, x, y):
        self.wheel_dist = 20
        self.front = Wheel(x + 10, y)
        self.back = Wheel(x - 10, y)

        self.speed = 1

    def solve_stick(self):
        delta = self.front.pos - self.back.pos
        dist = delta.length()

        diff = (dist - self.wheel_dist) / dist
        correction = delta * 0.5 * diff

        self.front.pos -= correction
        self.back.pos += correction

    def update(self, keys, dt, canvas):
        gravity = 500

        self.front.update(gravity, dt)
        self.back.update(gravity, dt)

        self.resolve_wheel_collision(self.front, canvas)
        self.resolve_wheel_collision(self.back, canvas)

    def control(self, keys, dt):
        forward = pygame.Vector2(1, 0)#self.get_forward()

        impulse = 30  # tweak this, small value

        if keys[pygame.K_w]:
            # instead of moving pos, adjust prev to create velocity
            self.front.prev -= forward * impulse * dt
            self.back.prev  -= forward * impulse * dt

        if keys[pygame.K_s]:
            self.front.prev += forward * impulse * dt
            self.back.prev  += forward * impulse * dt

        # Lean by adjusting front wheel's velocity
        lean = 9
        if keys[pygame.K_a]:
            if self.front.pos.x > self.back.pos.x:
                self.front.prev.y += lean * dt
            else:
                self.front.prev.y -= lean * dt
        if keys[pygame.K_d]:
            if self.front.pos.x < self.back.pos.x:
                self.front.prev.y += lean * dt
            else:
                self.front.prev.y -= lean * dt
        
    def wheel_collides(self, wheel, canvas):
        for a in [i * 0.3 for i in range(21)]:  # ~0 → 6.3
            x = wheel.pos.x + wheel.radius * math.cos(a)
            y = wheel.pos.y + wheel.radius * math.sin(a)

            if 0 <= x < canvas.get_width() and 0 <= y < canvas.get_height():
                if canvas.get_at((int(x), int(y))).a > 0:
                    return True
        return False

    def resolve_wheel_collision(self, wheel, canvas):
        for _ in range(6):   # few iterations for stability
            for a in [i * 0.3 for i in range(21)]:
                x = math.floor(wheel.pos.x + wheel.radius * math.cos(a))
                y = math.floor(wheel.pos.y + wheel.radius * math.sin(a))

                if 0 <= x < canvas.get_width() and 0 <= y < canvas.get_height():
                    if canvas.get_at((int(x), int(y))).a > 0:
                        normal = pygame.Vector2(math.cos(a), math.sin(a))
                        wheel.pos -= normal * 1

    def resolve_collisions(self, canvas):
        self.resolve_wheel_collision(self.front, canvas)
        self.resolve_wheel_collision(self.back, canvas)


    def draw(self, surf):
        pygame.draw.line(surf, "black", self.front.pos, self.back.pos, 3)
        pygame.draw.circle(surf, "blue", self.front.pos, self.front.radius)
        pygame.draw.circle(surf, "red", self.back.pos, self.back.radius)
