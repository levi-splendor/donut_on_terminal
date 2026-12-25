import math

WIDTH = 80
HEIGHT = 24
TUBE_RADIUS = 1
DONUT_RADIUS = 2
DISTANCE = 5
SHADES = ".,-~:;=!*#$@"

def render_frame(a, b):
    screen = [" "] * (WIDTH * HEIGHT)
    depth = [0] * (WIDTH * HEIGHT)

    for i in range(90):
        theta = i * 0.07
        circle_x = DONUT_RADIUS + TUBE_RADIUS * math.cos(theta)
        circle_y = TUBE_RADIUS * math.sin(theta)

        for j in range(315):
            phi = j * 0.02

            x = circle_x * math.cos(phi)
            z = circle_x * math.sin(phi)

            tilted_y = circle_y * math.cos(a) - z * math.sin(a)
            tilted_z = circle_y * math.sin(a) + z * math.cos(a)

            final_x = x * math.cos(b) - tilted_y * math.sin(b)
            final_y = x * math.sin(b) + tilted_y * math.cos(b)

            closeness = 1 / (tilted_z + DISTANCE)
            column = WIDTH // 2 + round(30 * closeness * final_x)
            row = HEIGHT // 2 - round(15 * closeness * final_y)
            position = column + WIDTH * row

            normal_x = math.cos(theta) * math.cos(phi)
            normal_y = math.sin(theta)
            normal_z = math.cos(theta) * math.sin(phi)
            lit_y = normal_y * math.cos(a) - normal_z * math.sin(a)
            lit_z = normal_y * math.sin(a) + normal_z * math.cos(a)
            turned_y = normal_x * math.sin(b) + lit_y * math.cos(b)
            brightness = turned_y - lit_z

            if closeness > depth[position]:
                depth[position] = closeness
                shade = int(max(0, brightness) * 8)
                screen[position] = SHADES[shade]

    rows = []
    for row in range(HEIGHT):
        start = row * WIDTH
        rows.append("".join(screen[start:start + WIDTH]))

    return "\n".join(rows)