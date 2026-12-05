"""Exotic Four-Spheres -- a Mythos film (Cinematic Charter, rules 1-11).

The film explains the preprint

    OpenAI, "Exotic four-spheres detected by Khovanov homology",
    OpenAI Math Release, 4 December 2026 (github.com/openai/math, Apache-2.0).

The preprint claims that the smooth four-dimensional Poincare conjecture is
false. It builds homotopy 4-spheres X_i = X(K(p_i1), K(p_i2)) from two knots.
One torus in X_i, taken as j oppositely oriented parallel pairs, gives the
classes t^j of a squared trace

    t(gamma) = tr(G) tr(G^-1) = tr(G)^2 / det(G),

and the paper proves that these classes are linearly independent in the
rational gl_2 skein lasagna module, where the standard S^4 has only the class
of the empty surface. The film is a map of that argument. It is not a proof,
and the preprint is not refereed.

Rendering notes
---------------
* One continuous 3D world with nine stations 18 units apart along x. Formulas
  that the camera zooms into lie on the floor (z = 0) in front of each deck and
  are read from straight above. Formulas over 3D set pieces sit on one card.
* Every 3D object is drawn from formulas in this file: the torus knot T(2,5),
  its Khovanov ranks, the Vandermonde box, the polygon slot counts of table
  (2.3) of the paper, and a real slice of the matching surface cut out by
  equations (3.6) of the paper for sample parameters.
* A 2-sphere stands for a 4-manifold in every picture. The film says so.
"""

from manim import *
import numpy as np

# --------------------------------------------------------------------------
# Palette: the cast list
# --------------------------------------------------------------------------
INK = "#0c0c0b"
IVORY = "#faf9f5"
FOG = "#b0aea5"
CORAL = "#d97757"     # the torus, the exotic sphere X_i
SKY = "#6a9bcc"       # the standard sphere, the mirror torus, the caps
GOLD = "#d4a27f"      # the number: G, the trace t, the knots
OLIVE = "#788c5d"     # structure: O, Y, R, the Khovanov grid
OLIVE_TXT = "#a3b58a"
EMBER = "#e8623c"     # what cancels, what fails
DECK = "#191b20"

HEAD_FONT = "Poppins"
CAP_FONT = "Lora"

# --------------------------------------------------------------------------
# Mathematics (every on-screen number comes from here)
# --------------------------------------------------------------------------
# Rational Khovanov homology of the torus knot T(2,5): bidegrees (h, j) of rank one.
KH_T25 = [(0, 3), (0, 5), (2, 7), (3, 11), (4, 11), (5, 15)]


def euler_characteristic(table):
    """Graded Euler characteristic as {j: coefficient}, zero coefficients removed."""
    poly = {}
    for h, j in table:
        poly[j] = poly.get(j, 0) + (-1) ** h
    return {j: c for j, c in sorted(poly.items()) if c != 0}


JONES_T25 = euler_characteristic(KH_T25)            # {3: 1, 5: 1, 7: 1, 15: -1}
assert JONES_T25 == {3: 1, 5: 1, 7: 1, 15: -1}
CANCEL = [(h, j) for h, j in KH_T25 if j not in JONES_T25]   # the pair that cancels
assert CANCEL == [(3, 11), (4, 11)]

# The squared trace of a 2 x 2 matrix, and its invariance under scaling.
G_EX = np.array([[2.0, 1.0], [1.0, 1.0]])
C_EX = 3.0


def squared_trace(g):
    return float(np.trace(g) * np.trace(np.linalg.inv(g)))


T_EX = squared_trace(G_EX)
assert abs(T_EX - np.trace(G_EX) ** 2 / np.linalg.det(G_EX)) < 1e-9
assert abs(squared_trace(C_EX * G_EX) - T_EX) < 1e-9
TR1, DET1 = int(round(np.trace(G_EX))), int(round(np.linalg.det(G_EX)))
TR3, DET3 = int(round(np.trace(C_EX * G_EX))), int(round(np.linalg.det(C_EX * G_EX)))
T_INT = int(round(T_EX))

# Vandermonde: three values of t.
T_VALS = (-1.0, 0.5, 1.5)


def vandermonde(ts):
    return float(np.linalg.det(np.array([[1.0, t, t * t] for t in ts])))


VOL = vandermonde(T_VALS)
assert abs(VOL - np.prod([T_VALS[j] - T_VALS[i] for i in range(3) for j in range(i + 1, 3)])) < 1e-9

# Table (2.3) of the paper: the interfaces (slot tori) on the four polygons.
POLYGON_SLOTS = [["03", "06", "57", "05"], ["13", "23"], ["14", "17", "46"], ["24", "25"]]
SLOT_COUNTS = [len(p) for p in POLYGON_SLOTS]
N_SLOTS = sum(SLOT_COUNTS)
assert N_SLOTS == 11 and len({s for p in POLYGON_SLOTS for s in p}) == 11

# Equations (3.6) of the paper for sample parameters c = C = 1, h = H' = 1/2:
#   x - 2 = h (x^2 + y^2 + c^2 - c x y - 4),   y - 2 = H' (X^2 + Y^2 + C^2 - C X Y - 4).
C_S, H_S = 1.0, 0.5


def conic(a, b):
    """Residual of one equation (3.6): a - 2 - h (a^2 + b^2 + c^2 - c a b - 4)."""
    return a - 2 - H_S * (a * a + b * b + C_S * C_S - C_S * a * b - 4)


def match_y(x):
    return (x + np.sqrt((2 - x) * (3 * x - 2))) / 2


def match_Y(x, X):
    return (X + np.sqrt(8 * match_y(x) - 4 - 3 * X * X)) / 2


for _x, _X in ((1.0, 0.0), (1.4, 0.3), (1.8, -0.6)):
    assert abs(conic(_x, match_y(_x))) < 1e-9
    _y, _Y = match_y(_x), match_Y(_x, _X)
    assert abs(_y - 2 - H_S * (_X * _X + _Y * _Y + C_S * C_S - C_S * _X * _Y - 4)) < 1e-9

# --------------------------------------------------------------------------
# World layout: nine stations along x
# --------------------------------------------------------------------------
P = [np.array([18.0 * k, 0.0, 0.0]) for k in range(9)]
FLOOR = np.array([0.0, -9.0, 0.0])           # where the floor formula of a station lies
TOP = dict(phi=0.0, theta=-90 * DEGREES)


def glow(m, color, width=3.0, halo=9.0, halo_op=0.15, opacity=1.0):
    m.set_fill(opacity=0)
    m.set_stroke(color, width=width, opacity=opacity)
    m.set_stroke(color, width=halo, opacity=halo_op * opacity, background=True)
    return m


def polyline(points, color, width=3.0, halo=9.0, halo_op=0.15, opacity=1.0):
    m = VMobject()
    m.set_points_as_corners(np.asarray(points, dtype=float))
    return glow(m, color, width=width, halo=halo, halo_op=halo_op, opacity=opacity)


def thin(points, color, width=1.4, opacity=0.6):
    m = VMobject()
    m.set_points_as_corners(np.asarray(points, dtype=float))
    m.set_fill(opacity=0)
    m.set_stroke(color, width=width, opacity=opacity)
    return m


def bead(point, color=IVORY, radius=0.10):
    core = Dot3D(point=point, radius=radius, color=color, resolution=(6, 6))
    halo = Dot3D(point=point, radius=radius * 2.2, color=color, resolution=(6, 6)).set_opacity(0.16)
    return VGroup(halo, core)


def stand(mob):
    """Stand a flat mobject upright in the xz-plane, facing the -y side."""
    return mob.rotate(PI / 2, axis=RIGHT)


def deck(center, w=14.0, h=8.0, op=0.10):
    lines = VGroup()
    for x in np.arange(-w / 2, w / 2 + 1e-6, 1.0):
        lines.add(Line([x, -h / 2, 0], [x, h / 2, 0]))
    for y in np.arange(-h / 2, h / 2 + 1e-6, 1.0):
        lines.add(Line([-w / 2, y, 0], [w / 2, y, 0]))
    lines.set_stroke(FOG, width=1, opacity=op)
    plate = Rectangle(width=w, height=h).set_stroke(GOLD, width=1.6, opacity=0.34)
    plate.set_fill(DECK, opacity=0.55)
    return VGroup(plate, lines).shift(center)


def make_sky(w, h, seed=4):
    """Procedural night sky: ink base, two faint nebulae in the palette, vignette, stars."""
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    nx = (x - w / 2) / (w / 2)
    ny = (y - h / 2) / (h / 2)
    r2 = nx * nx * 0.8 + ny * ny
    base = np.array([12, 12, 11], np.float32)
    lift = np.array([19, 22, 32], np.float32)
    mixv = np.clip(1 - r2 * 0.75, 0, 1)[..., None]
    img = base * (1 - mixv) + lift * mixv
    band1 = np.exp(-((ny * 1.0 - nx * 0.45 + 0.2) ** 2) / 0.07)
    band2 = np.exp(-((ny * 0.8 + nx * 0.7 - 0.45) ** 2) / 0.11)
    ripple = 0.55 + 0.45 * np.sin(nx * 5.1 + 0.4) * np.sin(ny * 4.3 - 0.7)
    img += (band1 * ripple * 6.5)[..., None] * np.array([0.5, 0.72, 1.0], np.float32)
    img += (band2 * ripple * 5.0)[..., None] * np.array([1.0, 0.6, 0.42], np.float32)
    img *= (1 - 0.45 * np.clip(r2, 0, 1.6) ** 1.4)[..., None]
    n = int(w * h / 2300)
    xs = rng.integers(2, w - 2, n)
    ys = rng.integers(2, h - 2, n)
    mag = rng.random(n) ** 3.4
    tint = rng.random(n)
    for sx, sy, mg, tt in zip(xs, ys, mag, tint):
        col = np.array([255, 244, 228], np.float32) if tt < 0.6 else np.array([214, 228, 255], np.float32)
        peak = 30 + 190 * mg
        img[sy, sx] += col / 255 * peak
        if mg > 0.45:
            for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                img[sy + dy, sx + dx] += col / 255 * peak * 0.3
    img = np.clip(img, 0, 255).astype(np.uint8)
    return np.concatenate([img, np.full((h, w, 1), 255, np.uint8)], axis=-1)


# --------------------------------------------------------------------------
# Geometry builders
# --------------------------------------------------------------------------
def sphere_pt(ph, th, R):
    return np.array([R * np.sin(ph) * np.cos(th), R * np.sin(ph) * np.sin(th), R * np.cos(ph)])


def wire_sphere(center, R, color, n_lat=6, n_lon=10, width=1.6, opacity=0.75, shear=0.0, n=60):
    """A round sphere drawn by its grid. ``shear`` twists the grid, not the sphere:
    every grid point stays on the same round sphere."""
    curves = VGroup()
    for i in range(1, n_lat + 1):
        ph = PI * i / (n_lat + 1)
        th = np.linspace(0, TAU, n)
        dph = 0.22 * shear * np.sin(3 * th)
        pts = [sphere_pt(ph + d, t, R) for t, d in zip(th, dph)]
        curves.add(thin(np.array(pts) + center, color, width=width, opacity=opacity))
    for k in range(n_lon):
        th0 = TAU * k / n_lon
        ph = np.linspace(0.02, PI - 0.02, n)
        pts = [sphere_pt(p, th0 + shear * np.sin(2 * p), R) for p in ph]
        curves.add(thin(np.array(pts) + center, color, width=width, opacity=opacity))
    return curves


def torus_pt(u, v, R, r):
    return np.array([(R + r * np.cos(v)) * np.cos(u), (R + r * np.cos(v)) * np.sin(u), r * np.sin(v)])


def wire_torus(center, R, r, color, n_mer=14, n_lon=6, width=1.5, opacity=0.7, u_max=TAU, n=48):
    """A torus of revolution drawn by meridians and longitudes, up to the angle u_max."""
    curves = VGroup()
    for k in range(n_mer + 1):
        u = TAU * k / n_mer
        if u > u_max + 1e-9:
            break
        vs = np.linspace(0, TAU, 25)
        curves.add(thin(np.array([torus_pt(u, v, R, r) for v in vs]) + center, color, width, opacity))
    if u_max > 0.05:
        us = np.linspace(0, u_max, max(4, int(n * u_max / TAU)))
        for k in range(n_lon):
            v = TAU * k / n_lon
            curves.add(thin(np.array([torus_pt(u, v, R, r) for u in us]) + center, color, width, opacity))
    return curves


def torus_knot_points(p, q, R, r, n=700):
    s = np.linspace(0, TAU, n)
    return np.array([torus_pt(p * t, q * t, R, r) for t in s])


def bar_path(angle, n=80):
    """One arched bar of the schematic construction: it leaves O and returns to it."""
    s = np.linspace(0, PI, n)
    rad = 1.15 + 2.5 * np.sin(s)
    ang = angle + 0.42 * np.cos(s)
    return np.stack([rad * np.cos(ang), rad * np.sin(ang), 1.5 + 0.9 * np.sin(s)], axis=1)


def coil_around(path, turns=5, radius=0.24, n=400):
    """A coil around a space path: the knot that a knot bar carries (schematic)."""
    idx = np.linspace(0.12, 0.88, n) * (len(path) - 1)
    base = np.array([path[int(i)] * (1 - (i - int(i))) + path[min(int(i) + 1, len(path) - 1)] * (i - int(i)) for i in idx])
    tang = np.gradient(base, axis=0)
    tang /= np.linalg.norm(tang, axis=1)[:, None]
    up = np.array([0.0, 0.0, 1.0])
    n1 = np.cross(tang, up)
    n1 /= np.linalg.norm(n1, axis=1)[:, None]
    n2 = np.cross(tang, n1)
    a = np.linspace(0, TAU * turns, n)
    return base + radius * (np.cos(a)[:, None] * n1 + np.sin(a)[:, None] * n2)


def vdm_world(origin, a, b, c):
    """The point (1, t, t^2)-coordinates (a, b, c) in the world of station 5."""
    return origin + np.array([3.0 * a, 1.5 * b, 0.72 * c])


def match_world(center, x, X):
    """A point of the real slice of the matching surface, coordinates (x, X, Y)."""
    return center + np.array([(x - 1.4) * 6.4, X * 3.6, 0.4 + (match_Y(x, X) - 0.3) * 2.2])


class ExoticFourSpheresJourney(ThreeDScene):
    # ------------------------------------------------------------------ #
    # Narration layer (fixed in frame)                                    #
    # ------------------------------------------------------------------ #
    def setup_layers(self):
        self.cap_mob = None
        self.hud_mob = None

    def _swap(self, attr, new, run_time, shift):
        old = getattr(self, attr)
        anims = []
        if old is not None:
            anims.append(FadeOut(old))
        if new is not None:
            self.add_fixed_in_frame_mobjects(new)
            anims.append(FadeIn(new, shift=shift))
        setattr(self, attr, new)
        if anims:
            self.play(*anims, run_time=run_time)
        if old is not None:
            self.remove_fixed_in_frame_mobjects(old)
            self.remove(old)

    def say(self, text, run_time=0.5, hold=0.0):
        """Lower-third caption; replaces the previous one."""
        new = None
        if text:
            line = Text(text, font=CAP_FONT, slant=ITALIC, font_size=30, color=IVORY)
            if line.width > 12.4:
                line.scale_to_fit_width(12.4)
            plate = RoundedRectangle(corner_radius=0.16, width=line.width + 0.7, height=line.height + 0.44)
            plate.set_stroke(width=0).set_fill(INK, opacity=0.7)
            new = VGroup(plate, line).to_edge(DOWN, buff=0.34)
        self._swap("cap_mob", new, run_time, UP * 0.08)
        if hold:
            self.wait(hold)

    def hud(self, formula, run_time=0.7):
        """Formula card at the top of the frame, used over 3D set pieces."""
        new = None
        if formula is not None:
            if formula.width > 11.6:
                formula.scale_to_fit_width(11.6)
            plate = RoundedRectangle(corner_radius=0.2, width=formula.width + 0.9, height=formula.height + 0.55)
            plate.set_stroke(GOLD, width=1.2, opacity=0.4).set_fill(INK, opacity=0.76)
            formula.move_to(plate)
            new = VGroup(plate, formula).to_edge(UP, buff=0.36)
        self._swap("hud_mob", new, run_time, DOWN * 0.08)

    def headline(self, text, sub=None, hold=1.6, font_size=66):
        self.say(None, run_time=0.3)
        self.hud(None, run_time=0.3)
        title = VGroup(*[Text(line, font=HEAD_FONT, weight=BOLD, font_size=font_size, color=IVORY)
                         for line in text.split("\n")]).arrange(DOWN, buff=0.28)
        if title.width > 11.8:
            title.scale_to_fit_width(11.8)
        rule = Line(LEFT * 0.5, RIGHT * 0.5).set_stroke(GOLD, width=3)
        group = VGroup(rule, title).arrange(DOWN, buff=0.45)
        if sub:
            subline = Text(sub, font=CAP_FONT, slant=ITALIC, font_size=30, color=GOLD)
            if subline.width > 11.4:
                subline.scale_to_fit_width(11.4)
            group.add(subline)
            group.arrange(DOWN, buff=0.45)
        group.move_to(ORIGIN)
        dim = Rectangle(width=16.5, height=9.6).set_stroke(width=0).set_fill(INK, opacity=0.84)
        self.add_fixed_in_frame_mobjects(dim, group)
        self.play(FadeIn(dim), FadeIn(group, shift=UP * 0.15), run_time=0.9)
        self.wait(hold)
        self.play(FadeOut(group, shift=UP * 0.3), FadeOut(dim), run_time=0.75)
        self.remove_fixed_in_frame_mobjects(dim, group)
        self.remove(dim, group)

    # ------------------------------------------------------------------ #
    # Camera grammar                                                      #
    # ------------------------------------------------------------------ #
    def fly(self, center, phi, theta, zoom, run_time=3.2, out=(), into=()):
        self.say(None, run_time=0.3)
        self.hud(None, run_time=0.3)
        anims = [FadeOut(m) for m in out] + [FadeIn(m) for m in into]
        self.move_camera(frame_center=center, phi=phi, theta=theta, zoom=zoom,
                         run_time=run_time, added_anims=anims)
        for m in out:
            self.remove(m)

    def sweep(self, dtheta, run_time, anims=()):
        """A slow turn of the camera about the vertical; the set piece is never still."""
        self.move_camera(theta=self.camera.get_theta() + dtheta * DEGREES, run_time=run_time,
                         rate_func=smooth, added_anims=list(anims))

    def floor_formula(self, C, *parts, font_size=58, dy=0.0, colors=None):
        f = MathTex(*parts, font_size=font_size, color=IVORY)
        if f.width > 12.4:
            f.scale_to_fit_width(12.4)
        f.move_to(C + FLOOR + UP * dy)
        for i, col in (colors or {}).items():
            f[i].set_color(col)
        return f

    def read(self, formula, text, run_time=2.6, extra=(), zoom=1.0):
        """Fly straight above a floor formula and show it."""
        self.say(None, run_time=0.3)
        self.hud(None, run_time=0.3)
        self.move_camera(frame_center=formula.get_center(), zoom=zoom, run_time=run_time,
                         added_anims=[FadeIn(formula), *extra], **TOP)
        self.say(text)

    def zoom_part(self, formula, ids, zoom, text, color=IVORY, hold=1.6, run_time=1.5):
        """Dim the formula, frame one part, fly straight above it. Returns the frame."""
        target = VGroup(*[formula[i] for i in ids])
        frame = SurroundingRectangle(target, color=color, buff=0.14, stroke_width=2.5, corner_radius=0.08)
        dims = [m.animate.set_opacity(0.22) for i, m in enumerate(formula) if i not in ids]
        self.say(text)
        self.move_camera(frame_center=target.get_center(), zoom=zoom, run_time=run_time,
                         added_anims=[*dims, Create(frame)], **TOP)
        self.wait(hold)
        return frame

    def pull_back(self, formula, frame, center=None, zoom=1.0, run_time=1.2):
        center = formula.get_center() if center is None else center
        self.move_camera(frame_center=center, zoom=zoom, run_time=run_time,
                         added_anims=[formula.animate.set_opacity(1), FadeOut(frame)], **TOP)
        self.remove(frame)

    # ------------------------------------------------------------------ #
    # Film                                                                #
    # ------------------------------------------------------------------ #
    def construct(self):
        self.setup_layers()
        cam = self.camera
        cam.should_apply_shading = False
        cam.set_background(make_sky(cam.pixel_width, cam.pixel_height))
        self.act_question()
        self.act_detector()
        self.act_lasagna()
        self.act_construction()
        self.act_torus()
        self.act_powers()
        self.act_puzzle()
        self.act_gluing()
        self.act_consequences()

    # ACT 1: the question ------------------------------------------------ #
    def act_question(self):
        C = P[0]
        mid = C + OUT * 2.1
        self.set_camera_orientation(phi=68 * DEGREES, theta=-112 * DEGREES, zoom=0.92, frame_center=mid)
        deck0 = deck(C)
        std = wire_sphere(mid, 2.0, SKY)
        self.play(FadeIn(deck0), run_time=0.8)
        self.play(LaggedStart(*[Create(c) for c in std], lag_ratio=0.05), run_time=2.6)
        self.headline("Exotic Four-Spheres",
                      sub="detected by Khovanov homology  ·  a preprint of 4 December 2026", hold=2.2)
        self.say("A 2-sphere stands in for the 4-sphere in every picture of this film.")
        self.sweep(18, 2.6)
        self.headline("Is every smooth 4-sphere\nthe standard one?")

        f1 = MathTex(r"M \simeq S^4", r"\;\Longrightarrow\;", r"M \cong_{\mathrm{diff}} S^4", r"\;?",
                     font_size=52, color=IVORY)
        f1[3].set_color(GOLD)
        self.hud(f1)
        self.say("The conjecture: a smooth 4-manifold shaped like a sphere is the standard sphere.")
        self.sweep(16, 3.0)

        exo = wire_sphere(mid + RIGHT * 2.7, 2.0, CORAL, shear=0.9)
        self.say("Take a second sphere. Same points, but a different smooth grid.")
        self.move_camera(theta=self.camera.get_theta() + 10 * DEGREES, zoom=0.8, run_time=2.8,
                         added_anims=[std.animate.shift(LEFT * 2.7),
                                      LaggedStart(*[Create(c) for c in exo], lag_ratio=0.04)])
        f2 = MathTex(r"X \simeq S^4", r"\;\Longrightarrow\;", r"X \approx_{\mathrm{top}} S^4",
                     font_size=52, color=IVORY)
        f2[0].set_color(CORAL)
        f2[2].set_color(SKY)
        self.hud(f2)
        self.say("Freedman, 1982: such a manifold is homeomorphic to the 4-sphere.")
        self.sweep(14, 2.8)
        f3 = MathTex(r"X \approx_{\mathrm{top}} S^4", r"\quad\text{but}\quad", r"X \cong_{\mathrm{diff}} S^4",
                     r"\;?", font_size=52, color=IVORY)
        f3[3].set_color(GOLD)
        self.hud(f3)
        self.say("Homeomorphic is not diffeomorphic. Milnor found exotic 7-spheres in 1956.")
        self.sweep(14, 3.0)
        self.say("In dimension four, nobody knew. This preprint claims an answer.", hold=1.2)
        self.sweep(10, 2.2)
        self.st = VGroup(deck0, std, exo)

    # ACT 2: the detector ------------------------------------------------ #
    def act_detector(self):
        C = P[1]
        deck1 = deck(C)
        mid = C + OUT * 2.2
        self.fly(mid, 66 * DEGREES, -58 * DEGREES, 0.95, out=list(self.st), into=[deck1])
        self.headline("The detector:\nKhovanov homology")

        R, r = 2.2, 0.85
        ghost = wire_torus(mid, R, r, FOG, n_mer=18, n_lon=6, width=1.0, opacity=0.22)
        knot = polyline(torus_knot_points(2, 5, R, r) + mid, GOLD, width=4.0, halo=13.0, halo_op=0.2)
        self.say("The torus knot T(2,5) winds twice one way and five times the other.")
        self.play(FadeIn(ghost), run_time=0.8)
        self.move_camera(theta=-84 * DEGREES, run_time=4.2, rate_func=smooth,
                         added_anims=[Create(knot, run_time=4.0, rate_func=linear)])
        f_kh = MathTex(r"\mathrm{Kh}(K)", "=", r"\bigoplus_{h,\,j}", r"\mathrm{Kh}^{h,j}(K)",
                       font_size=52, color=IVORY)
        f_kh[0].set_color(OLIVE_TXT)
        f_kh[3].set_color(OLIVE_TXT)
        self.hud(f_kh)
        self.say("Khovanov homology gives the knot a table of vector spaces.")
        self.sweep(-14, 2.6)

        # the table, as columns over a grid of bidegrees (h, j)
        def cell(h, j):
            return C + np.array([(h - 2.5) * 1.25, (j - 9.0) * 0.56, 0.0])

        grid = VGroup()
        for h in range(6):
            grid.add(Line(cell(h, 2), cell(h, 16)))
        for j in range(3, 16, 2):
            grid.add(Line(cell(-0.5, j), cell(5.5, j)))
        grid.set_stroke(OLIVE, width=1.4, opacity=0.5)
        ax_h = stand(MathTex("h", font_size=44, color=OLIVE_TXT)).move_to(cell(6.1, 3) + OUT * 0.3)
        ax_j = stand(MathTex("j", font_size=44, color=OLIVE_TXT)).move_to(cell(-0.9, 16) + OUT * 0.3)
        cols, tags = VGroup(), VGroup()
        for h, j in KH_T25:
            col = Prism(dimensions=[0.5, 0.3, 1.5]).move_to(cell(h, j) + OUT * 0.75)
            col.set_fill(OLIVE, opacity=0.85).set_stroke(IVORY, width=0.8, opacity=0.7)
            cols.add(col)
            tags.add(stand(MathTex(rf"({h},{j})", font_size=30, color=IVORY)).move_to(cell(h, j) + OUT * 1.85))
        self.say("For T(2,5), six of the spaces are not zero. Each is one line.")
        self.move_camera(frame_center=C + OUT * 1.2, phi=62 * DEGREES, theta=-96 * DEGREES, zoom=1.0, run_time=3.0,
                         added_anims=[knot.animate.scale(0.4).shift(LEFT * 5.4 + OUT * 0.5),
                                      FadeOut(ghost), FadeIn(grid), FadeIn(ax_h), FadeIn(ax_j)])
        self.play(LaggedStart(*[GrowFromEdge(c, IN) for c in cols], lag_ratio=0.18),
                  LaggedStart(*[FadeIn(t) for t in tags], lag_ratio=0.18), run_time=2.6)
        self.sweep(12, 2.4)

        # floor: the graded Euler characteristic
        f_eu = self.floor_formula(C, r"\sum_{h,\,j}", r"(-1)^{h}", r"q^{\,j}", r"\dim_{\mathbb{Q}}\mathrm{Kh}^{h,j}(K)",
                                  "=", r"\hat{J}_K(q)", colors={3: OLIVE_TXT, 5: GOLD})
        self.read(f_eu, "Add the dimensions with alternating signs: the Jones polynomial.")
        self.wait(1.0)
        fr = self.zoom_part(f_eu, [1], 2.3, "The sign depends on h. Neighbouring columns can cancel.", color=EMBER)
        self.pull_back(f_eu, fr)
        f_j = self.floor_formula(C, r"\hat{J}_{T(2,5)}(q)", "=", r"q^{3}", "+", r"q^{5}", "+", r"q^{7}",
                                 r"-\,q^{11}+q^{11}", r"-\,q^{15}", dy=-1.9, colors={0: GOLD, 7: EMBER})
        self.say("For T(2,5) the six lines give five terms, and two of them cancel.")
        self.move_camera(frame_center=C + FLOOR + DOWN * 0.95, zoom=1.0, run_time=1.4,
                         added_anims=[FadeIn(f_j)], **TOP)
        self.wait(0.8)
        fr = self.zoom_part(f_j, [7], 2.4, "The polynomial forgets this pair. The homology keeps both.", color=EMBER)
        self.pull_back(f_j, fr, center=C + FLOOR + DOWN * 0.95)
        hot = [cols[KH_T25.index(c)] for c in CANCEL]
        self.say(None, run_time=0.3)
        self.move_camera(frame_center=C + OUT * 1.2, phi=62 * DEGREES, theta=-84 * DEGREES, zoom=1.05, run_time=2.8,
                         added_anims=[FadeOut(f_eu), FadeOut(f_j), *[m.animate.set_fill(EMBER, opacity=0.95) for m in hot]])
        self.say("So the homology sees more than the polynomial. That is the detector.", hold=0.8)
        self.sweep(-12, 2.4)
        self.st = VGroup(deck1, knot, grid, ax_h, ax_j, cols, tags)

    # ACT 3: surfaces in a 4-manifold ------------------------------------ #
    def act_lasagna(self):
        C = P[2]
        deck2 = deck(C)
        mid = C + OUT * 2.7
        self.fly(mid, 68 * DEGREES, -112 * DEGREES, 0.9, out=list(self.st), into=[deck2])
        self.headline("Now measure surfaces\ninside a 4-manifold.")

        big = wire_sphere(mid, 2.7, FOG, n_lat=7, n_lon=12, width=1.2, opacity=0.4)
        centers = [mid + np.array(v) for v in ([-1.25, -0.3, -0.5], [1.2, 0.5, -0.2], [0.1, -0.2, 1.25])]
        balls, links = VGroup(), VGroup()
        for c in centers:
            balls.add(wire_sphere(c, 0.5, OLIVE, n_lat=3, n_lon=6, width=1.3, opacity=0.9, n=30))
            th = np.linspace(0, TAU, 60)
            ring = np.stack([0.5 * np.cos(th), 0.5 * np.sin(th), 0.12 * np.sin(2 * th)], axis=1) + c
            links.add(polyline(ring, GOLD, width=3.0, halo=8.0))
        a, b, c3 = centers

        def sheet_pt(u, v):
            base = a * (1 - u) * (1 - v) + b * u * (1 - v) + c3 * v
            return base + np.array([0, 0.35 * np.sin(PI * u) * np.sin(PI * (1 - v)), 0.0])

        sheet = Surface(sheet_pt, u_range=[0, 1], v_range=[0, 1], resolution=(9, 9), fill_opacity=0.32,
                        checkerboard_colors=False, stroke_color=CORAL, stroke_width=0.9)
        sheet.set_fill(CORAL, opacity=0.32)
        self.say("This ball is a 4-manifold X. The picture is a schematic.")
        self.play(LaggedStart(*[Create(m) for m in big], lag_ratio=0.03), run_time=2.2)
        self.sweep(12, 2.0)
        self.say("Cut out small balls. On the boundary of each ball lies a link.")
        self.move_camera(theta=self.camera.get_theta() + 12 * DEGREES, run_time=2.6,
                         added_anims=[FadeIn(balls), LaggedStart(*[Create(m) for m in links], lag_ratio=0.3)])
        self.say("Each ball carries a class in the Khovanov homology of its link.")
        self.sweep(12, 2.6)
        self.say("A surface joins the links. Together they are a lasagna filling.")
        self.move_camera(theta=self.camera.get_theta() + 14 * DEGREES, run_time=2.8, added_anims=[FadeIn(sheet)])
        f_s = MathTex(r"\mathcal{S}(X)", "=", r"\operatorname{span}_{\mathbb{Q}}\{\text{lasagna fillings of } X\}",
                      r"\,/\,\sim", font_size=48, color=IVORY)
        f_s[0].set_color(CORAL)
        self.hud(f_s)
        self.say("The skein lasagna module: all fillings, up to replacing a ball by its class.")
        self.sweep(16, 3.2)

        pole = bead(mid + sphere_pt(0.5, 2.2, 2.7), IVORY, radius=0.11)
        self.say("On the standard sphere, a filling always misses a point.")
        self.move_camera(theta=self.camera.get_theta() + 10 * DEGREES, run_time=2.2,
                         added_anims=[FadeIn(pole), *[m.animate.set_stroke(SKY, opacity=0.55) for m in big]])
        one = wire_sphere(mid, 0.75, OLIVE, n_lat=4, n_lon=8, width=1.4, opacity=0.9, n=36)
        inner = VGroup(balls, links, sheet)
        self.say("So it lies in one ball: a number times the empty surface.")
        self.move_camera(theta=self.camera.get_theta() + 12 * DEGREES, run_time=2.8,
                         added_anims=[inner.animate.scale(0.22, about_point=mid).set_opacity(0.0), FadeIn(one)])
        self.remove(inner)
        f_std = MathTex(r"\mathcal{S}(S^4)", "=", r"\mathbb{Q}\cdot[\varnothing]", font_size=54, color=IVORY)
        f_std[0].set_color(SKY)
        self.hud(f_std)
        self.say("The module of the standard sphere is one line. Could another sphere have more?")
        self.sweep(16, 3.2)
        self.st = VGroup(deck2, big, pole, one)

    # ACT 4: a sphere from two knots ------------------------------------- #
    def act_construction(self):
        C = P[3]
        deck3 = deck(C)
        mid = C + OUT * 1.6
        self.fly(mid, 62 * DEGREES, -70 * DEGREES, 0.82, out=list(self.st), into=[deck3])
        self.headline("Build a sphere\nfrom two knots.")

        body = wire_sphere(C + OUT * 1.5, 1.15, OLIVE, n_lat=5, n_lon=9, width=1.5, opacity=0.85)
        lab_o = stand(MathTex("O", font_size=54, color=OLIVE_TXT)).move_to(C + OUT * 3.1)
        self.say("Start with one piece, O. Its boundary is a 3-manifold Y.")
        self.play(LaggedStart(*[Create(m) for m in body], lag_ratio=0.03), FadeIn(lab_o), run_time=2.0)
        self.sweep(10, 1.8)

        angles = [45 * DEGREES, 135 * DEGREES, 225 * DEGREES, 315 * DEGREES]
        names = ["03", "12", "45", "67"]
        paths = [bar_path(a) + C for a in angles]
        bars = VGroup(*[polyline(p, GOLD if k < 2 else FOG, width=6.0, halo=14.0, halo_op=0.12)
                        for k, p in enumerate(paths)])
        self.say("Attach four bars. The paper names them 03, 12, 45 and 67.")
        self.move_camera(theta=self.camera.get_theta() + 14 * DEGREES, run_time=2.8,
                         added_anims=[LaggedStart(*[Create(b) for b in bars], lag_ratio=0.25)])
        coils = VGroup(*[polyline(coil_around(paths[k]), IVORY, width=2.2, halo=6.0) for k in range(2)])
        lab_k = VGroup(*[stand(MathTex(rf"K_{k}", font_size=66, color=GOLD)).move_to(
            C + np.array([4.3 * np.cos(angles[k]), 4.3 * np.sin(angles[k]), 3.0])) for k in range(2)])
        self.say("Two of the bars carry knots, K zero and K one.")
        self.move_camera(theta=self.camera.get_theta() + 14 * DEGREES, run_time=3.0,
                         added_anims=[LaggedStart(*[Create(c) for c in coils], lag_ratio=0.4), FadeIn(lab_k)])

        cap_at = [C + np.array([3.6 * np.cos(a), 3.6 * np.sin(a), 1.5]) for a in (0, PI / 2, PI, 3 * PI / 2)]
        loops = VGroup()
        for cpt in cap_at:
            th = np.linspace(0, TAU, 50)
            loops.add(polyline(np.stack([0.62 * np.cos(th), 0.62 * np.sin(th), np.zeros_like(th)], axis=1) + cpt,
                               EMBER, width=3.2, halo=9.0))
        f_pi = MathTex(r"\pi_1\bigl(W(K_0,K_1)\bigr)", r"\cong", r"F_4", "=", r"\langle m_0,m_1,m_2,m_3\rangle",
                       font_size=48, color=IVORY)
        f_pi[4].set_color(EMBER)
        self.hud(f_pi)
        self.say("Call the result W. It has four free loops, one at each gap.")
        self.move_camera(theta=self.camera.get_theta() + 14 * DEGREES, run_time=2.8,
                         added_anims=[LaggedStart(*[Create(m) for m in loops], lag_ratio=0.2)])

        caps = VGroup(*[wire_torus(cpt, 0.62, 0.24, SKY, n_mer=12, n_lon=5, width=1.3, opacity=0.9, n=36)
                        for cpt in cap_at])
        f_x = MathTex("X", "=", "W", r"\cup_{\partial W}", r"\coprod_{j=0}^{3}\bigl(T_j^2\times D^2\bigr)", "=",
                      "O", r"\cup_Y", "Z", font_size=48, color=IVORY)
        f_x[0].set_color(CORAL)
        f_x[4].set_color(SKY)
        f_x[6].set_color(OLIVE_TXT)
        self.hud(f_x)
        self.say("Close the four gaps with caps. Each cap is a torus times a disk.")
        self.move_camera(theta=self.camera.get_theta() + 14 * DEGREES, run_time=3.0,
                         added_anims=[LaggedStart(*[FadeIn(m) for m in caps], lag_ratio=0.2)])
        self.say("The loop at a gap bounds the disk of its cap. It dies.")
        self.move_camera(theta=self.camera.get_theta() + 12 * DEGREES, run_time=2.8,
                         added_anims=[LaggedStart(*[m.animate.scale(0.02).set_opacity(0) for m in loops], lag_ratio=0.2)])
        self.remove(loops)
        f_hs = MathTex(r"\pi_1(X)=1", r",\quad", r"\chi(X)=2", r"\;\Longrightarrow\;", r"X(K_0,K_1)\simeq S^4",
                       font_size=48, color=IVORY)
        f_hs[4].set_color(CORAL)
        self.hud(f_hs)
        self.say("No loops are left and the Euler characteristic is two: a homotopy sphere.")
        self.sweep(16, 3.2)
        self.say("This holds for every pair of knots. Proposition 2.3 of the paper.", hold=0.6)
        self.sweep(12, 2.4)

        f_fam = self.floor_formula(C, "X_i", "=", r"X\bigl(", r"K(p_{i1})", ",", r"K(p_{i2})", r"\bigr)",
                                   r",\quad i\ge 1", colors={0: CORAL, 3: GOLD, 5: GOLD})
        self.read(f_fam, "The paper picks a sequence of pairs of knots.")
        self.wait(0.8)
        fr = self.zoom_part(f_fam, [3], 2.3, "K(p) is a satellite of the torus knot T(2,p), p a prime.", color=GOLD)
        self.pull_back(f_fam, fr)
        self.say("By Freedman, every X i is homeomorphic to the 4-sphere.", hold=1.4)
        self.say(None, run_time=0.3)
        self.move_camera(frame_center=mid, phi=62 * DEGREES, theta=-60 * DEGREES, zoom=0.86, run_time=2.4,
                         added_anims=[FadeOut(f_fam)])
        self.st = VGroup(deck3, body, lab_o, bars, coils, lab_k, caps)

    # ACT 5: one torus, one number (the big zoom) ------------------------ #
    def act_torus(self):
        C = P[4]
        deck4 = deck(C)
        mid = C + OUT * 1.6
        self.fly(mid, 60 * DEGREES, -64 * DEGREES, 0.95, out=list(self.st), into=[deck4])
        self.headline("One torus. Two orientations.\nOne number.")

        R, r = 2.3, 0.7
        # the surface U at angle 0, and the loop gamma in it
        u_sq = Polygon(*[mid + np.array([R + dx, 0, dz]) for dx, dz in ((-1.25, -1.25), (1.25, -1.25), (1.25, 1.25), (-1.25, 1.25))])
        u_sq.set_fill(OLIVE, opacity=0.22).set_stroke(OLIVE, width=1.6, opacity=0.8)
        lab_u = stand(MathTex("U", font_size=46, color=OLIVE_TXT)).move_to(mid + np.array([R + 1.0, -0.02, 1.0]))
        vs = np.linspace(0, TAU, 60)
        gamma = polyline(np.array([torus_pt(0, v, R, r) for v in vs]) + mid, GOLD, width=4.0, halo=12.0, halo_op=0.2)
        lab_g = stand(MathTex(r"\gamma", font_size=50, color=GOLD)).move_to(mid + np.array([R, -0.02, 0.0]))
        self.say("Inside a cut of X lies a surface U. In it, a loop gamma.")
        self.play(FadeIn(u_sq), FadeIn(lab_u), Create(gamma), FadeIn(lab_g), run_time=2.0)
        self.sweep(-10, 2.0)

        sweep_u = ValueTracker(0.02)
        torus = always_redraw(lambda: wire_torus(mid, R, r, CORAL, n_mer=18, n_lon=7, width=1.6, opacity=0.85,
                                                 u_max=sweep_u.get_value()))
        self.add(torus)
        self.say("Sweep the loop around a circle. It draws a torus.")
        self.move_camera(theta=-96 * DEGREES, run_time=4.4, rate_func=smooth,
                         added_anims=[sweep_u.animate(run_time=4.2, rate_func=smooth).set_value(TAU)])
        torus.clear_updaters()
        mirror = wire_torus(mid, R, r + 0.2, SKY, n_mer=18, n_lon=7, width=1.3, opacity=0.6)

        def arrows(rad, sign, color):
            out = VGroup()
            for u0 in (0.6, 2.7, 4.8):
                p0 = torus_pt(u0, PI / 2, R, rad) + mid
                p1 = torus_pt(u0 + sign * 0.42, PI / 2, R, rad) + mid
                out.add(Arrow(p0, p1, buff=0, stroke_width=5, max_tip_length_to_length_ratio=0.45).set_color(color))
            return out

        ar1, ar2 = arrows(r, 1, CORAL), arrows(r + 0.2, -1, SKY)
        self.say("Take a parallel copy with the opposite orientation.")
        self.move_camera(theta=-116 * DEGREES, run_time=3.4,
                         added_anims=[LaggedStart(*[Create(m) for m in mirror], lag_ratio=0.02), FadeIn(ar1), FadeIn(ar2)])
        f_g = MathTex("G", "=", r"\text{holonomy around }\gamma", r"\;\in\;\mathrm{PGL}_2", font_size=48, color=IVORY)
        f_g[0].set_color(GOLD)
        self.hud(f_g)
        rider = bead(torus_pt(0, 0, R, r) + mid, GOLD, radius=0.12)
        self.say("A representation gives the loop a 2 by 2 matrix G, up to scale.")
        self.add(rider)
        self.move_camera(theta=-100 * DEGREES, run_time=3.2, added_anims=[MoveAlongPath(rider, gamma, rate_func=linear)])

        f_t = self.floor_formula(C, r"t(\gamma)", "=", r"\operatorname{tr}(G)", r"\operatorname{tr}(G^{-1})", "=",
                                 r"\frac{\operatorname{tr}(G)^{2}}{\det G}", font_size=64,
                                 colors={0: GOLD, 2: CORAL, 3: SKY, 5: GOLD})
        self.read(f_t, "The pair of tori evaluates to one function of G: the squared trace.")
        self.wait(1.2)
        fr = self.zoom_part(f_t, [2, 3], 2.0, "One torus reads the trace of G. Its mirror reads that of the inverse.",
                            color=IVORY)
        self.pull_back(f_t, fr)
        fr = self.zoom_part(f_t, [5], 3.0, "For a 2 by 2 matrix, the product is trace squared over determinant.",
                            color=GOLD, hold=2.4, run_time=2.2)
        self.say("Scale G by a number c. Top and bottom both gain c squared.", hold=2.4)
        self.pull_back(f_t, fr, run_time=1.6)
        ex1 = MathTex(r"G=\begin{pmatrix}2&1\\1&1\end{pmatrix}", r":\quad",
                      rf"t=\frac{{{TR1}^{{2}}}}{{{DET1}}}={T_INT}", font_size=46, color=IVORY)
        ex2 = MathTex(rf"{int(C_EX)}\,G", r":\quad", rf"t=\frac{{{TR3}^{{2}}}}{{{DET3}}}={T_INT}", font_size=46, color=IVORY)
        ex1[2].set_color(GOLD)
        ex2[2].set_color(GOLD)
        ex = VGroup(ex1, ex2).arrange(RIGHT, buff=1.3).move_to(C + FLOOR + DOWN * 2.1)
        self.say("An example: this matrix G, and three times G, give the same number, nine.")
        self.move_camera(frame_center=C + FLOOR + DOWN * 1.0, zoom=1.0, run_time=1.4,
                         added_anims=[FadeIn(ex1), FadeIn(ex2)], **TOP)
        self.wait(2.2)
        self.say("So t is a function on PGL 2 characters. Its powers matter next.", hold=1.8)
        self.say(None, run_time=0.3)
        self.move_camera(frame_center=mid, phi=60 * DEGREES, theta=-80 * DEGREES, zoom=0.95, run_time=2.4,
                         added_anims=[FadeOut(f_t), FadeOut(ex)])
        self.st = VGroup(deck4, u_sq, lab_u, gamma, lab_g, torus, mirror, ar1, ar2, rider)

    # ACT 6: powers that never collapse ---------------------------------- #
    def act_powers(self):
        C = P[5]
        deck5 = deck(C)
        org = C + np.array([-2.6, -0.4, 0.25])
        mid = C + OUT * 1.8
        self.fly(mid, 66 * DEGREES, -46 * DEGREES, 0.95, out=list(self.st), into=[deck5])
        self.headline("j pairs of tori\ngive the power t to the j.")

        ax = VGroup(Line(org, vdm_world(org, 1.25, 0, 0)), Line(vdm_world(org, 0, -1.8, 0), vdm_world(org, 0, 2.2, 0)),
                    Line(org, vdm_world(org, 0, 0, 4.2))).set_stroke(FOG, width=1.6, opacity=0.6)
        ts = np.linspace(-1.7, 2.05, 90)
        par = polyline(np.array([vdm_world(org, 1, t, t * t) for t in ts]), GOLD, width=3.6, halo=11.0)
        plane = Polygon(*[vdm_world(org, 1, b, c) for b, c in ((-1.9, 0), (2.25, 0), (2.25, 4.3), (-1.9, 4.3))])
        plane.set_fill(GOLD, opacity=0.07).set_stroke(GOLD, width=1.0, opacity=0.4)
        ax_l = VGroup(stand(MathTex("1", font_size=40, color=FOG)).move_to(vdm_world(org, 1.42, 0, 0) + OUT * 0.3),
                      stand(MathTex("t", font_size=40, color=FOG)).move_to(vdm_world(org, 0, 2.45, 0) + OUT * 0.3),
                      stand(MathTex("t^{2}", font_size=40, color=FOG)).move_to(vdm_world(org, 0, 0, 4.6)))
        f_c = MathTex(r"t\;\longmapsto\;", r"\bigl(1,\;t,\;t^{2}\bigr)", font_size=50, color=IVORY)
        f_c[1].set_color(GOLD)
        self.hud(f_c)
        self.say("Plot the first three powers of t as one point in space.")
        self.play(FadeIn(ax), FadeIn(ax_l), FadeIn(plane), run_time=0.9)
        self.move_camera(theta=-58 * DEGREES, run_time=3.2, added_anims=[Create(par, rate_func=linear)])

        t2 = ValueTracker(T_VALS[1])

        def box():
            vals = (T_VALS[0], t2.get_value(), T_VALS[2])
            v = [vdm_world(ORIGIN, 1, t, t * t) for t in vals]
            g = VGroup()
            for k, col in enumerate((CORAL, IVORY, SKY)):
                g.add(Line(org, org + v[k]).set_stroke(col, width=4.5))
                g.add(Dot3D(org + v[k], radius=0.09, color=col, resolution=(6, 6)))
            edges = [(v[0], v[1]), (v[0], v[2]), (v[1], v[0]), (v[1], v[2]), (v[2], v[0]), (v[2], v[1]),
                     (v[0] + v[1], v[2]), (v[0] + v[2], v[1]), (v[1] + v[2], v[0])]
            for base, step in edges:
                g.add(Line(org + base, org + base + step).set_stroke(FOG, width=1.5, opacity=0.6))
            return g

        solid = always_redraw(box)
        self.say("Choose three values of t. Three arrows span a box.")
        self.move_camera(theta=-70 * DEGREES, run_time=2.8, added_anims=[FadeIn(solid)])
        f_v = MathTex(r"\det\begin{pmatrix}1&t_1&t_1^{2}\\1&t_2&t_2^{2}\\1&t_3&t_3^{2}\end{pmatrix}", "=",
                      r"\prod_{i<j}(t_j-t_i)", rf"={VOL:.2f}", r"\neq 0", font_size=42, color=IVORY)
        f_v[2].set_color(GOLD)
        f_v[4].set_color(EMBER)
        self.hud(f_v)
        self.say("Its volume is the product of the differences of the three values.")
        self.sweep(-12, 2.6)
        self.say("The box goes flat only when two of the values are equal.")
        self.move_camera(theta=-96 * DEGREES, run_time=3.0, added_anims=[t2.animate.set_value(T_VALS[0])])
        self.move_camera(theta=-108 * DEGREES, run_time=2.6, added_anims=[t2.animate.set_value(T_VALS[1])])
        solid.clear_updaters()
        f_i = MathTex(r"\sum_{j=0}^{n} c_j\,t^{\,j}=0", r"\;\Longrightarrow\;", r"c_0=\cdots=c_n=0",
                      font_size=50, color=IVORY)
        self.hud(f_i)
        self.say("So where t varies, no linear relation holds among its powers.")
        self.sweep(14, 2.8)

        # j pairs of tori <-> t^j
        col_at = C + np.array([3.5, 0.6, 0.0])
        pairs, labs = VGroup(), VGroup()
        for j in range(4):
            z = 0.75 + 1.0 * j
            for i in range(j):
                cx = col_at + np.array([(i - (j - 1) / 2) * 0.98, 0, z])
                pairs.add(wire_torus(cx, 0.3, 0.095, CORAL, n_mer=8, n_lon=3, width=1.4, opacity=0.95, n=24))
                pairs.add(wire_torus(cx, 0.3, 0.17, SKY, n_mer=8, n_lon=3, width=1.0, opacity=0.6, n=24))
            tex = "1" if j == 0 else ("t" if j == 1 else rf"t^{{{j}}}")
            labs.add(stand(MathTex(tex, font_size=52, color=GOLD)).move_to(col_at + np.array([2.15, 0, z])))
        f_j = MathTex(r"\bigl[\,j\ \text{torus pairs}\,\bigr]", r"\;\longleftrightarrow\;", r"t^{\,j}",
                      r",\qquad j=0,1,2,\dots", font_size=48, color=IVORY)
        f_j[0].set_color(CORAL)
        f_j[2].set_color(GOLD)
        self.hud(f_j)
        self.say("No pair is the number one. One pair is t. Two pairs, t squared.")
        self.move_camera(theta=-84 * DEGREES, run_time=3.2,
                         added_anims=[LaggedStart(*[FadeIn(m) for m in pairs], lag_ratio=0.08),
                                      LaggedStart(*[FadeIn(m) for m in labs], lag_ratio=0.3)])
        self.say("Theorem 1.1 claims: in X i all these classes are linearly independent.", hold=0.8)
        self.sweep(-12, 2.6)
        self.st = VGroup(deck5, ax, ax_l, par, plane, solid, pairs, labs)

    # ACT 7: the puzzle and the cut -------------------------------------- #
    def act_puzzle(self):
        C = P[6]
        deck6 = deck(C)
        mid = C + OUT * 2.1
        self.fly(mid, 66 * DEGREES, -108 * DEGREES, 0.95, out=list(self.st), into=[deck6])
        self.headline("A sphere has no room\nfor a trace that varies.")

        sph = wire_sphere(mid, 1.9, CORAL, shear=0.9, width=1.4, opacity=0.6)
        lat = ValueTracker(1.25)

        def loop():
            th = np.linspace(0, TAU, 60)
            return polyline(np.array([sphere_pt(lat.get_value(), t, 1.93) for t in th]) + mid, GOLD, width=3.6, halo=10.0)

        lp = always_redraw(loop)
        self.play(LaggedStart(*[Create(m) for m in sph], lag_ratio=0.03), run_time=1.8)
        self.add(lp)
        f_l = MathTex(r"\pi_1(X)=1", r"\;\Longrightarrow\;", r"\rho:\pi_1(X)\to\mathrm{PGL}_2", r"\ \text{is trivial}",
                      font_size=48, color=IVORY)
        f_l[2].set_color(GOLD)
        self.hud(f_l)
        self.say("On a homotopy sphere every loop shrinks. Every matrix G becomes the identity.")
        self.move_camera(theta=-92 * DEGREES, run_time=3.6, added_anims=[lat.animate.set_value(0.03)])
        lp.clear_updaters()
        self.say("Then t is constant. How can its powers be independent?", hold=1.0)
        self.sweep(10, 2.0)

        # the cut: four polygons
        ring_at = [C + np.array(v) for v in ([-4.2, 1.2, 1.5], [-1.4, -1.0, 1.5], [1.4, 1.2, 1.5], [4.2, -1.0, 1.5])]
        pcol = [CORAL, GOLD, SKY, OLIVE_TXT]
        pname = ["x", "y", "X", "Y"]
        rings, slots, plabs = VGroup(), VGroup(), VGroup()
        for j, (cpt, n) in enumerate(zip(ring_at, SLOT_COUNTS)):
            th = np.linspace(0, TAU, 60)
            rings.add(polyline(np.stack([1.05 * np.cos(th), 1.05 * np.sin(th), np.zeros_like(th)], axis=1) + cpt,
                               pcol[j], width=2.6, halo=8.0))
            for k in range(n):
                a = TAU * k / n + 0.4
                slots.add(wire_torus(cpt + np.array([1.05 * np.cos(a), 1.05 * np.sin(a), 0]), 0.2, 0.08, pcol[j],
                                     n_mer=8, n_lon=3, width=1.3, opacity=0.95, n=20))
            plabs.add(stand(MathTex(pname[j], font_size=52, color=pcol[j])).move_to(cpt + OUT * 0.75))
        self.say("The answer of the paper: cut the sphere open.")
        self.move_camera(frame_center=C + OUT * 1.4, theta=-84 * DEGREES, zoom=0.9, run_time=3.0,
                         added_anims=[FadeOut(sph), FadeOut(lp), LaggedStart(*[Create(m) for m in rings], lag_ratio=0.2)])
        self.remove(sph, lp)
        f_n = MathTex("+".join(str(n) for n in SLOT_COUNTS), "=", str(N_SLOTS), r"\ \text{slot tori on four polygons}",
                      font_size=48, color=IVORY)
        f_n[2].set_color(GOLD)
        self.hud(f_n)
        self.say("On the cut, eleven tori lie on four circuits. The paper calls them polygons.")
        self.move_camera(theta=-74 * DEGREES, run_time=3.0,
                         added_anims=[LaggedStart(*[FadeIn(m) for m in slots], lag_ratio=0.08)])
        self.say("A torus can slide around its polygon. So one polygon carries one trace.")
        self.move_camera(theta=-90 * DEGREES, run_time=3.0,
                         added_anims=[LaggedStart(*[FadeIn(m) for m in plabs], lag_ratio=0.25),
                                      *[Rotate(rings[j], angle=TAU / 3, about_point=ring_at[j]) for j in range(4)]])
        eqs = VGroup(
            MathTex(r"x-2", "=", r"h\,\bigl(x^{2}+y^{2}+c^{2}-cxy-4\bigr)", font_size=40, color=IVORY),
            MathTex(r"y-2", "=", r"H'\bigl(X^{2}+Y^{2}+C^{2}-CXY-4\bigr)", font_size=40, color=IVORY),
            MathTex(r"Z^{2}", "=", r"(X^{2}-4)(x^{2}-4)+4(Y-2)", font_size=40, color=IVORY),
        ).arrange(DOWN, buff=0.16)
        self.hud(eqs)
        self.say("The four traces must solve the matching equations of the three bars.")
        self.sweep(12, 3.0)

        # a real slice of the matching surface
        surf = Surface(lambda u, v: match_world(C, u, v), u_range=[0.9, 1.9], v_range=[-0.7, 0.7], resolution=(14, 12),
                       fill_opacity=0.5, checkerboard_colors=False, stroke_color=OLIVE_TXT, stroke_width=0.8)
        surf.set_fill(OLIVE, opacity=0.5)
        f_il = MathTex(r"\text{illustration: a real slice for } c=C=1,\ h=H'=\tfrac{1}{2}", font_size=38, color=IVORY)
        self.hud(f_il)
        self.say("With the knot data fixed, the solutions form a smooth surface.")
        self.move_camera(frame_center=C + OUT * 1.8, phi=64 * DEGREES, theta=-62 * DEGREES, zoom=1.05, run_time=3.2,
                         added_anims=[FadeOut(rings), FadeOut(slots), FadeOut(plabs), FadeIn(surf)])
        self.remove(rings, slots, plabs)
        self.say("No rational curve through the chosen match moves the traces.")
        self.sweep(-12, 2.8)
        us = np.linspace(0.0, 1.0, 40)
        arc_pts = np.array([match_world(C, 1.4 + 0.34 * u, 0.0 + 0.46 * u - 0.3 * u * u) for u in us]) + OUT * 0.04
        arc = polyline(arc_pts, GOLD, width=4.4, halo=13.0, halo_op=0.22)
        start = bead(arc_pts[0], IVORY, radius=0.1)
        tip = Arrow(arc_pts[0], arc_pts[0] + 14.0 * (arc_pts[1] - arc_pts[0]), buff=0, stroke_width=4,
                    max_tip_length_to_length_ratio=0.3).set_color(IVORY)
        self.say("A formal arc does: a path written as a power series in u.")
        self.move_camera(theta=-86 * DEGREES, run_time=3.2, added_anims=[FadeIn(start), Create(arc), FadeIn(tip)])

        f_arc = self.floor_formula(C, "t(u)", "=", "t_0", "+", "t_1", "u", r"+\cdots", font_size=66,
                                   colors={0: GOLD, 2: GOLD, 4: EMBER})
        self.read(f_arc, "Along the arc, each polygon trace is a power series.")
        self.wait(0.8)
        fr = self.zoom_part(f_arc, [4], 2.5, "The first coefficient is not zero. So the paper can invert it.", color=EMBER)
        self.pull_back(f_arc, fr)
        self.say(None, run_time=0.3)
        self.move_camera(frame_center=C + OUT * 1.8, phi=64 * DEGREES, theta=-74 * DEGREES, zoom=1.0, run_time=2.2,
                         added_anims=[FadeOut(f_arc)])
        self.st = VGroup(deck6, surf, arc, start, tip)

    # ACT 8: the gluing --------------------------------------------------- #
    def act_gluing(self):
        C = P[7]
        deck7 = deck(C)
        mid = C + OUT * 2.0
        self.fly(mid, 66 * DEGREES, -66 * DEGREES, 0.92, out=list(self.st), into=[deck7])
        self.headline("Glue the pieces.\nThe powers survive.")

        o_side = wire_sphere(mid + LEFT * 3.4, 1.35, OLIVE, n_lat=5, n_lon=9, width=1.5, opacity=0.85)
        z_side = VGroup(wire_sphere(mid + RIGHT * 3.4, 1.35, SKY, n_lat=5, n_lon=9, width=1.4, opacity=0.6),
                        polyline(coil_around(np.stack([np.linspace(2.4, 4.4, 60) + mid[0], np.full(60, mid[1]),
                                                       np.full(60, mid[2] + 1.75)], axis=1), turns=5, radius=0.2),
                                 GOLD, width=2.4, halo=7.0))
        sheet = Polygon(*[mid + np.array([0, dy, dz]) for dy, dz in ((-1.9, -1.7), (1.9, -1.7), (1.9, 1.7), (-1.9, 1.7))])
        sheet.set_fill(GOLD, opacity=0.1).set_stroke(GOLD, width=1.4, opacity=0.7)
        lab = VGroup(stand(MathTex("O", font_size=50, color=OLIVE_TXT)).move_to(mid + LEFT * 3.4 + OUT * 1.9),
                     stand(MathTex("Z", font_size=50, color=SKY)).move_to(mid + RIGHT * 3.4 + OUT * 2.3),
                     stand(MathTex("Y", font_size=50, color=GOLD)).move_to(mid + OUT * 2.1))
        self.say("One cut, two sides: the piece O, and Z with the bars and caps.")
        self.play(FadeIn(o_side), FadeIn(z_side), FadeIn(sheet), FadeIn(lab), run_time=1.6)
        self.sweep(12, 2.4)
        self.say("Each side becomes a module over the algebra R of the cut Y.")
        self.move_camera(theta=self.camera.get_theta() + 12 * DEGREES, run_time=3.0,
                         added_anims=[o_side.animate.shift(RIGHT * 1.75), z_side.animate.shift(LEFT * 1.75),
                                      lab[0].animate.shift(RIGHT * 1.75), lab[1].animate.shift(LEFT * 1.75)])

        f_w = self.floor_formula(C, r"W^{\mathrm{fin}}", "=", r"N_{\mathrm{f}}", r"\otimes^{\mathbf{L}}_{R_{\mathrm{f}}}",
                                 r"K_{\mathrm{f}}", font_size=68, colors={0: CORAL, 2: SKY, 3: GOLD, 4: OLIVE_TXT})
        self.read(f_w, "Gluing is a tensor product of the two modules.")
        self.wait(0.8)
        fr = self.zoom_part(f_w, [2], 2.2, "N comes from the side Z: bars, collars and caps.", color=SKY)
        self.pull_back(f_w, fr, run_time=0.9)
        fr = self.zoom_part(f_w, [4], 2.2, "K comes from the side O.", color=OLIVE_TXT)
        self.pull_back(f_w, fr, run_time=0.9)
        fr = self.zoom_part(f_w, [3], 2.2, "The derived tensor over R sews them along Y.", color=GOLD)
        self.pull_back(f_w, fr)
        self.say(None, run_time=0.3)

        # the annular theorem: a solid torus and the arc group
        st_c = mid + OUT * 0.1
        solid = wire_torus(st_c, 2.2, 0.95, FOG, n_mer=18, n_lon=8, width=1.1, opacity=0.4)
        small = VGroup()
        for u0, col in ((0.7, CORAL), (2.9, SKY), (4.9, CORAL)):
            th = np.linspace(0, TAU, 40)
            cc = torus_pt(u0, 0, 2.2, 0.0)
            e1 = np.array([np.cos(u0), np.sin(u0), 0.0])
            pts = np.array([cc + 0.5 * np.cos(t) * e1 + 0.5 * np.sin(t) * OUT for t in th]) + st_c
            small.add(polyline(pts, col, width=3.0, halo=8.0))
        self.move_camera(frame_center=mid, phi=62 * DEGREES, theta=-70 * DEGREES, zoom=0.95, run_time=2.6,
                         added_anims=[FadeOut(f_w), FadeOut(o_side), FadeOut(z_side), FadeOut(sheet), FadeOut(lab),
                                      FadeIn(solid), LaggedStart(*[Create(m) for m in small], lag_ratio=0.3)])
        self.remove(o_side, z_side, sheet, lab)
        f_a = MathTex(r"\bigl(\text{annular heart, winding } 0\bigr)", r"\;\simeq\;", r"\operatorname{Rep}^{\mathrm{gr}}",
                      r"\bigl(\mathrm{PGL}_2[[u]]\bigr)", font_size=46, color=IVORY)
        f_a[3].set_color(GOLD)
        self.hud(f_a)
        self.say("Near each torus the cut is a solid torus. Theorem 7.1 describes it.")
        self.sweep(-14, 3.0)
        f_g = MathTex("g(u)", "=", "g_0", "+", r"g_1\,u", "+", r"g_2\,u^{2}", r"+\cdots", r"\;\in\;\mathrm{PGL}_2[[u]]",
                      font_size=48, color=IVORY)
        f_g[0].set_color(GOLD)
        self.hud(f_g)
        self.say("There the theory is the representations of a group of matrix power series.")
        self.sweep(-14, 3.0)

        # two injections: the powers of t_0 pass through two gates
        gates_x = (-2.2, 2.2)
        gates = VGroup()
        for gx in gates_x:
            th = np.linspace(0, TAU, 50)
            gates.add(polyline(np.stack([np.zeros_like(th), 1.5 * np.cos(th), 1.9 * np.sin(th)], axis=1)
                               + mid + RIGHT * gx + OUT * 0.2, FOG, width=2.2, halo=6.0))
        beads = VGroup()
        tags = VGroup()
        for j in range(4):
            p = mid + np.array([-5.0, 0, -1.1 + 0.9 * j])
            beads.add(bead(p, GOLD, radius=0.14))
            tex = "1" if j == 0 else ("t_0" if j == 1 else rf"t_0^{{{j}}}")
            tags.add(stand(MathTex(tex, font_size=40, color=GOLD)).move_to(p + LEFT * 0.75))
        f_ch = MathTex(r"\mathsf{A}_{\mathrm{f}}", r"\hookrightarrow", r"H^{0}_{\delta}N_{\mathrm{f}}^{+}",
                       r"\xrightarrow{\;-\otimes k_O\;}", r"H^{0}_{\delta}W^{\mathrm{fin}}", font_size=50, color=IVORY)
        f_ch[0].set_color(GOLD)
        f_ch[2].set_color(SKY)
        f_ch[4].set_color(CORAL)
        self.hud(f_ch)
        self.say("The powers of t zero start in a ring of functions on arcs.")
        self.move_camera(theta=-90 * DEGREES, phi=68 * DEGREES, run_time=2.8,
                         added_anims=[FadeOut(solid), FadeOut(small), FadeIn(gates), FadeIn(beads), FadeIn(tags)])
        self.remove(solid, small)
        self.say("The first map puts them in the module N. It is injective.")
        self.move_camera(theta=-80 * DEGREES, run_time=3.0,
                         added_anims=[beads.animate.shift(RIGHT * 5.0), tags.animate.shift(RIGHT * 5.0)])
        self.say("Sewing with the empty filling of O is injective too. No two powers merge.")
        self.move_camera(theta=-70 * DEGREES, run_time=3.0,
                         added_anims=[beads.animate.shift(RIGHT * 5.0), tags.animate.shift(RIGHT * 5.0)])
        self.say("On the right they are the classes of the torus pairs in X i.", hold=1.2)
        self.sweep(-10, 2.2)
        self.st = VGroup(deck7, gates, beads, tags)

    # ACT 9: what follows, and what is checked --------------------------- #
    def act_consequences(self):
        C = P[8]
        deck8 = deck(C)
        mid = C + OUT * 2.0
        self.fly(mid, 66 * DEGREES, -110 * DEGREES, 0.92, out=list(self.st), into=[deck8])
        self.headline("So the sphere is exotic,\nif the proof holds.")

        xi = wire_sphere(mid + LEFT * 1.95, 1.5, CORAL, shear=0.9, width=1.4, opacity=0.75)
        ss = wire_sphere(mid + RIGHT * 1.95, 1.5, FOG, width=1.3, opacity=0.6)
        neck = VGroup()
        for xk in np.linspace(-0.55, 0.55, 5):
            th = np.linspace(0, TAU, 30)
            neck.add(thin(np.stack([np.full_like(th, xk), 0.42 * np.cos(th), 0.42 * np.sin(th)], axis=1) + mid, IVORY, 1.4, 0.8))
        f_p = MathTex(r"P(X_i\,\#\,S)", r"\simeq", r"P(X_i)", r"\otimes_{\mathbb{C}}", r"P(S)", font_size=52, color=IVORY)
        f_p[2].set_color(CORAL)
        self.say("Join X i to any homotopy sphere S: a connected sum.")
        self.play(FadeIn(xi), FadeIn(ss), run_time=1.2)
        self.move_camera(theta=-96 * DEGREES, run_time=2.6, added_anims=[LaggedStart(*[Create(m) for m in neck], lag_ratio=0.2)])
        self.hud(f_p)
        self.say("Puncture each sphere. The complexes of the punctures multiply.")
        self.sweep(14, 2.8)

        f_d = self.floor_formula(C, r"\dim H^{*}P(X_i)=\infty", r"\;\Longrightarrow\;",
                                 r"\dim H^{*}P(X_i\,\#\,S)\in\{0,\infty\}", font_size=54, colors={0: CORAL})
        self.read(f_d, "Count dimensions. The torus classes make the first factor infinite.")
        self.wait(0.8)
        fr = self.zoom_part(f_d, [2], 2.0, "Infinity times any dimension is infinity or zero.", color=IVORY)
        self.pull_back(f_d, fr, run_time=0.9)
        f_d2 = self.floor_formula(C, r"\dim H^{*}P(S^4)", "=", "1", font_size=54, dy=-1.9, colors={0: SKY, 2: SKY})
        self.say("The standard sphere gives exactly one. Not zero, not infinity.")
        self.move_camera(frame_center=C + FLOOR + DOWN * 0.95, zoom=1.0, run_time=1.4, added_anims=[FadeIn(f_d2)], **TOP)
        self.wait(0.8)
        fr = self.zoom_part(f_d2, [2], 2.4, "So the connected sum is not the standard sphere.", color=SKY)
        self.pull_back(f_d2, fr, center=C + FLOOR + DOWN * 0.95)
        self.say(None, run_time=0.3)
        self.move_camera(frame_center=mid, phi=66 * DEGREES, theta=-78 * DEGREES, zoom=0.92, run_time=2.4,
                         added_anims=[FadeOut(f_d), FadeOut(f_d2)])
        f_th = MathTex(r"X_i\,\#\,S", r"\approx_{\mathrm{top}}", r"S^4", r",\qquad", r"X_i\,\#\,S",
                       r"\not\cong_{\mathrm{diff}}", r"S^4", font_size=52, color=IVORY)
        f_th[0].set_color(CORAL)
        f_th[4].set_color(CORAL)
        f_th[5].set_color(EMBER)
        self.hud(f_th)
        self.say("So the sum is homeomorphic to the 4-sphere, and not diffeomorphic to it.")
        self.sweep(-14, 3.0)

        # handles
        ball = wire_sphere(mid, 1.6, FOG, width=1.3, opacity=0.6)
        s = np.linspace(0, PI, 60)
        foot = sphere_pt(50 * DEGREES, 0.0, 1.6)          # where the handle meets the ball
        arch = np.stack([foot[0] * np.cos(s), np.zeros_like(s), foot[2] + 1.5 * np.sin(s)], axis=1) + mid
        handle = VGroup(*[polyline(arch + off, CORAL, width=3.0, halo=9.0)
                          for off in (np.array([0, 0.22, 0]), np.array([0, -0.22, 0]))])
        f_h = MathTex(r"\text{no 1-handles}", r"\;\Longrightarrow\;", r"\dim H^{*}P=1", font_size=50, color=IVORY)
        f_h[2].set_color(SKY)
        self.hud(f_h)
        self.say("A sphere built without 1-handles would also give one. So a 1-handle is needed.")
        self.move_camera(theta=-96 * DEGREES, run_time=3.2,
                         added_anims=[FadeOut(xi), FadeOut(ss), FadeOut(neck), FadeIn(ball),
                                      LaggedStart(*[Create(m) for m in handle], lag_ratio=0.3)])
        self.remove(xi, ss, neck)
        self.say("Turn the decomposition upside down: a 3-handle is needed too.")
        self.sweep(-14, 2.8)
        hole = wire_sphere(mid + sphere_pt(1.0, -1.9, 1.6), 0.45, EMBER, n_lat=3, n_lon=6, width=1.4, opacity=0.95, n=28)
        f_b = MathTex(r"(X_i\,\#\,S)\setminus\operatorname{int}B^4", r"\;\not\hookrightarrow\;", r"S^4",
                      r"\quad\text{smoothly}", font_size=50, color=IVORY)
        f_b[0].set_color(CORAL)
        f_b[1].set_color(EMBER)
        self.hud(f_b)
        self.say("Remove a small ball. What is left is an exotic 4-ball.")
        self.move_camera(theta=-80 * DEGREES, run_time=3.0, added_anims=[FadeOut(handle), FadeIn(hole)])
        self.remove(handle)
        self.say("It has no smooth embedding in the standard 4-sphere.", hold=0.8)
        self.sweep(-12, 2.6)

        self.headline("A map of the argument,\nnot the proof.",
                      sub="177 pages  ·  a preprint  ·  not refereed  ·  no Lean proof of this paper", hold=3.0)
        self.say("The proof also rests on a companion manuscript on gluing. Experts must read both.")
        self.sweep(-16, 3.6)
        self.say(None, run_time=0.4)
        card = VGroup(
            Text("Exotic four-spheres detected by Khovanov homology", font=HEAD_FONT, weight=BOLD, font_size=38, color=IVORY),
            Text("OpenAI  ·  4 December 2026  ·  github.com/openai/math", font=CAP_FONT, slant=ITALIC, font_size=28, color=GOLD),
            Text("Film: Math-To-Manim, operated by Claude Fable 5.2", font=CAP_FONT, slant=ITALIC, font_size=24, color=FOG),
        ).arrange(DOWN, buff=0.4)
        if card.width > 12.4:
            card.scale_to_fit_width(12.4)
        dim = Rectangle(width=16.5, height=9.6).set_stroke(width=0).set_fill(INK, opacity=0.86)
        self.add_fixed_in_frame_mobjects(dim, card)
        self.play(FadeIn(dim), FadeIn(card, shift=UP * 0.12), run_time=1.2)
        self.wait(3.2)
        self.play(FadeOut(card), run_time=1.0)
        self.wait(0.4)
