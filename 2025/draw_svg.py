import svgwrite

points = [tuple(map(int, line.split(','))) for line in open('day9a/input.dat').read().splitlines()]

xs, ys = zip(*points)
min_x, min_y = min(xs), min(ys)

points = [(x - min_x, y - min_y) for x, y in points]

dwg = svgwrite.Drawing("path.svg")
dwg.add(dwg.polyline(points, fill="none", stroke="black", stroke_width=20))
dwg.save()
