import turtle 
import colorsys
import math
import sys

screen = turtle.Screen()
screen.setup(width=950, height=950)
screen.bgcolor("black")
screen.title("Quantum")
screen.tracer(3)
t = turtle.Turtle()
t.speed(0)
t.width(1)
t.hideturtle()
hud = turtle.Turtle()
hud.speed(0)
hud.hideturtle()
hud.penup()

is_paused = False
hear_beat_speed = 3.0
num_rings = 18
twist_factor = 1.2
manifold_mode = 0
palette_idx = 0
camera_distance = 420.0
master_time = 0.0
rot_x = 0.0
rot_y = 0.0
rot_z = 0.0


# Minimal demo to show something and keep the window open
def demo_draw():
	t.clear()
	t.color("cyan")
	t.penup()
	t.goto(0, -100)
	t.pendown()
	t.circle(100)
	hud.clear()
	hud.color("white")
	hud.goto(-440,220)
	try:
		hud.write("Demo running", font=("Arial", 12, "normal"))
	except Exception:
		# write/font may not be supported in some environments
		pass
	screen.update()
	screen.ontimer(demo_draw, 100)


# Animated heart rings
screen.tracer(0, 0)

def heart_point(theta):
	x = 16 * math.sin(theta) ** 3
	y = 13 * math.cos(theta) - 5 * math.cos(2 * theta) - 2 * math.cos(3 * theta) - math.cos(4 * theta)
	return x, y


def draw_frame():
	global master_time
	t.clear()
	hud.clear()
	t.pensize(3)
	t.color("red")
	steps = 150
	scale = 5.0
	for ring in range(max(1, num_rings)):
		phase = master_time * hear_beat_speed + ring * (2 * math.pi / max(1, num_rings)) * twist_factor
		offset = ring * 2.0
		first = True
		for i in range(steps + 1):
			theta = i / steps * 2 * math.pi
			hx, hy = heart_point(theta)
			x = (hx * scale + offset) * math.cos(phase) - (hy * scale) * math.sin(phase)
			y = (hx * scale + offset) * math.sin(phase) + (hy * scale) * math.cos(phase)
			if first:
				t.penup()
				t.goto(x, y)
				t.pendown()
				first = False
			else:
				t.goto(x, y)

	try:
		hud.color("white")
		hud.goto(-420, 420)
		hud.write(f"Time: {master_time:.2f}", font=("Arial", 12, "normal"))
	except Exception:
		pass

	screen.update()
	master_time += 0.06
	screen.ontimer(draw_frame, 30)


draw_frame()
screen.mainloop()