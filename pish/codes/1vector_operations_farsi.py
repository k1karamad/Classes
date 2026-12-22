from manim import *
import numpy as np

# ------------------------------------------------------------
# متن فارسی:
# Manim از Pango استفاده می‌کند و Pango خودش حروف را به هم می‌چسباند
# و جهت راست‌به‌چپ را درست می‌کند. بنابراین نباید متن را قبلاً با
# arabic_reshaper / python-bidi پردازش کرد (پردازش دوباره باعث
# حروف جدا و برعکس می‌شود). متن فارسی مستقیم به Text داده می‌شود.
# ------------------------------------------------------------
def fa(s):
    return s


def _pick_font():
    """اولین فونتی که نصب است و حروف فارسی دارد."""
    preferred = ["Vazirmatn", "Vazir", "Noto Sans Arabic",
                 "Noto Naskh Arabic", "DejaVu Sans"]
    try:
        import manimpango
        available = set(manimpango.list_fonts())
        for name in preferred:
            if name in available:
                return name
    except Exception:
        pass
    return preferred[0]


FA_FONT = _pick_font()


BG = "#F7F9FC"
INK = "#172033"
GRID = "#C8D9F0"
AXIS = "#64748B"
BLUE = "#2563EB"       # vector A
ORANGE = "#EA310C"     # vector B
GREEN = "#1FF208"      # result
PURPLE = "#7C3AED"     # transformed / negative vector
RED = "#DC2626"


class VectorLesson(Scene):
    def construct(self):
        self.camera.background_color = BG

        self.intro()
        self.addition_examples()
        self.subtraction_examples()
        self.scalar_examples()
        self.unit_circle_examples()

        end = self.heading("پایان آموزش", "جمع، تفریق، ضرب عدد در بردار و دایره مثلثاتی")
        self.play(FadeIn(end))
        self.wait(2)
        self.play(FadeOut(end))

    # ---------- Common layout ----------
    def heading(self, title, subtitle=""):
        title_mob = Text(fa(title), font=FA_FONT, font_size=35, color=INK, weight=BOLD)
        title_mob.to_edge(UP, buff=0.28)
        subtitle_mob = Text(fa(subtitle), font=FA_FONT, font_size=19, color="#475569")
        subtitle_mob.next_to(title_mob, DOWN, buff=0.10)
        group = VGroup(title_mob, subtitle_mob)
        return group

    def intro(self):
        h = self.heading(
            "آموزش عملیات برداری",
            "همهٔ بردارها روی دستگاه مختصات رسم می‌شوند"
        )
        self.play(FadeIn(h, shift=DOWN * 0.2))
        self.wait(2)
        self.play(FadeOut(h))

    def make_plane(self, vectors, extra_points=None):
        """ساخت دستگاه مختصات؛ محورها فقط تا جایی که لازم است ادامه دارند
        و واحد x و y روی صفحه هم‌اندازه است."""
        pts = [(float(p[0]), float(p[1])) for p in vectors]
        if extra_points:
            pts += [(float(p[0]), float(p[1])) for p in extra_points]

        pad = 1.0
        x_min = min([0.0] + [p[0] for p in pts]) - pad
        x_max = max([0.0] + [p[0] for p in pts]) + pad
        y_min = min([0.0] + [p[1] for p in pts]) - pad
        y_max = max([0.0] + [p[1] for p in pts]) + pad

        # حداقل بازه تا صفحه برای بردارهای کوچک بیش از حد بزرگ نشود
        if x_max - x_min < 6:
            c = (x_max + x_min) / 2
            x_min, x_max = c - 3, c + 3
        if y_max - y_min < 6:
            c = (y_max + y_min) / 2
            y_min, y_max = c - 3, c + 3
        x_min, x_max = np.floor(x_min), np.ceil(x_max)
        y_min, y_max = np.floor(y_min), np.ceil(y_max)

        # اندازهٔ یک واحد روی صفحه (برای x و y یکسان)
        unit = min(10.6 / (x_max - x_min), 5.25 / (y_max - y_min), 0.9)
        plane = NumberPlane(
            x_range=[x_min, x_max, 1],
            y_range=[y_min, y_max, 1],
            x_length=unit * (x_max - x_min),
            y_length=unit * (y_max - y_min),
            background_line_style={
                "stroke_color": GRID,
                "stroke_width": 1,
                "stroke_opacity": 0.72,
            },
            axis_config={
                "stroke_color": AXIS,
                "stroke_width": 2.6,
                "include_ticks": True,
                "tick_size": 0.055,
            },
            x_axis_config={"include_numbers": False},
            y_axis_config={"include_numbers": False},
        )
        plane.shift(DOWN * 0.28)

        # Axis labels sit at the ends, away from the origin and vector labels.
        xlab = MathTex("x", color=INK, font_size=30)
        xlab.next_to(plane.x_axis.get_end(), DOWN, buff=0.10)
        ylab = MathTex("y", color=INK, font_size=30)
        ylab.next_to(plane.y_axis.get_end(), LEFT, buff=0.10)

        origin = Dot(plane.c2p(0, 0), radius=0.045, color=INK)
        return VGroup(plane, xlab, ylab, origin), plane

    def vector_arrow(self, plane, v, color, width=6):
        return Arrow(
            plane.c2p(0, 0),
            plane.c2p(float(v[0]), float(v[1])),
            buff=0,
            color=color,
            stroke_width=width,
            max_tip_length_to_length_ratio=0.13,
            max_stroke_width_to_length_ratio=7,
        )

    def vector_label(self, plane, v, tex, color, side=1):
        """برچسب با زمینهٔ روشن و جابه‌جایی عمود بر بردار؛ روی خط قرار نمی‌گیرد."""
        p = plane.c2p(float(v[0]), float(v[1]))
        direction = np.array([float(v[0]), float(v[1]), 0.0])
        norm = np.linalg.norm(direction[:2])
        if norm < 1e-8:
            offset = UP * 0.42
        else:
            unit = direction / norm
            normal = np.array([-unit[1], unit[0], 0.0])
            offset = side * normal * 0.43
            if abs(offset[1]) < 0.18:
                offset += UP * 0.25
        label = MathTex(tex, color=color, font_size=29)
        label.move_to(p + offset)
        bg = BackgroundRectangle(label, color=BG, fill_opacity=0.96, buff=0.07)
        return VGroup(bg, label)

    def formula_line(self, tex, color=INK):
        mob = MathTex(tex, color=color, font_size=34)
        mob.to_edge(DOWN, buff=0.23)
        bg = BackgroundRectangle(mob, color=BG, fill_opacity=0.98, buff=0.12)
        return VGroup(bg, mob)

    def show_example(self, title, subtitle, vectors, result, formula,
                     operation="add", scalar=None, duration=2):
        """نمایش یک مثال روی یک دستگاه مختصات مستقل."""
        h = self.heading(title, subtitle)
        all_points = list(vectors) + [result]
        if operation == "add":
            all_points.append((vectors[0][0] + vectors[1][0],
                               vectors[0][1] + vectors[1][1]))
        elif operation == "subtract":
            all_points.append((-vectors[1][0], -vectors[1][1]))
        scene_group, plane = self.make_plane(all_points)

        self.play(FadeIn(h), Create(scene_group[0]), FadeIn(scene_group[1:]))
        self.wait(0.25)

        if operation in ("add", "subtract"):
            a, b = vectors
            arr_a = self.vector_arrow(plane, a, BLUE)
            arr_b = self.vector_arrow(plane, b, ORANGE)
            lab_a = self.vector_label(plane, a, r"\vec A", BLUE, side=1)
            lab_b = self.vector_label(plane, b, r"\vec B", ORANGE, side=-1)

            self.play(GrowArrow(arr_a), FadeIn(lab_a))
            self.play(GrowArrow(arr_b), FadeIn(lab_b))

            if operation == "add":
                # Parallelogram construction: translated copies are dashed.
                tip_a = plane.c2p(*a)
                tip_b = plane.c2p(*b)
                tip_r = plane.c2p(*result)
                copy_b = DashedLine(tip_a, tip_r, color=ORANGE, stroke_width=3)
                copy_a = DashedLine(tip_b, tip_r, color=BLUE, stroke_width=3)
                self.play(Create(copy_b), Create(copy_a), run_time=0.65)
            else:
                # A - B = A + (-B); draw -B as a separate arrow for clarity.
                minus_b = (-b[0], -b[1])
                arr_minus_b = self.vector_arrow(plane, minus_b, PURPLE, width=5)
                lab_minus_b = self.vector_label(
                    plane, minus_b, r"-\vec B", PURPLE, side=1
                )
                self.play(GrowArrow(arr_minus_b), FadeIn(lab_minus_b))
                self.wait(0.25)

            arr_r = self.vector_arrow(plane, result, GREEN, width=7)
            lab_r = self.vector_label(plane, result, r"\vec R", GREEN, side=-1)
            self.play(GrowArrow(arr_r), FadeIn(lab_r))
            formula_mob = self.formula_line(formula)
            self.play(FadeIn(formula_mob))
            self.wait(duration)
            self.play(
                FadeOut(VGroup(h, scene_group, arr_a, arr_b, lab_a, lab_b,
                               arr_r, lab_r, formula_mob)),
                *([FadeOut(copy_b), FadeOut(copy_a)] if operation == "add" else
                  [FadeOut(arr_minus_b), FadeOut(lab_minus_b)])
            )
        elif operation == "scalar":
            a = vectors[0]
            arr_a = self.vector_arrow(plane, a, BLUE)
            lab_a = self.vector_label(plane, a, r"\vec A", BLUE, side=1)
            arr_r = self.vector_arrow(plane, result, GREEN, width=7)
            lab_r = self.vector_label(plane, result, r"k\vec A", GREEN, side=-1)
            self.play(GrowArrow(arr_a), FadeIn(lab_a))
            self.play(GrowArrow(arr_r), FadeIn(lab_r))
            formula_mob = self.formula_line(formula)
            self.play(FadeIn(formula_mob))
            self.wait(duration)
            self.play(FadeOut(VGroup(h, scene_group, arr_a, lab_a,
                                     arr_r, lab_r, formula_mob)))

    # ---------- 1. Addition ----------
    def addition_examples(self):
        examples = [
            ((2, 4), (4, 2), (6, 6),
             r"\vec A + \vec B = \begin{pmatrix}2\\4\end{pmatrix}"
             r"+\begin{pmatrix}4\\2\end{pmatrix}"
             r"=\begin{pmatrix}6\\6\end{pmatrix}",
             "مثال ۱: جمع دو بردار با مؤلفه‌های مثبت"),
            ((-3, 5), (4, -2), (1, 3),
             r"\vec A + \vec B = \begin{pmatrix}-3\\5\end{pmatrix}"
             r"+\begin{pmatrix}4\\-2\end{pmatrix}"
             r"=\begin{pmatrix}1\\3\end{pmatrix}",
             "مثال ۲: جمع مؤلفه‌های مثبت و منفی"),
            ((7, -4), (0, 0), (7, -4),
             r"\vec A + \vec B = \begin{pmatrix}7\\-4\end{pmatrix}"
             r"+\begin{pmatrix}0\\0\end{pmatrix}"
             r"=\begin{pmatrix}7\\-4\end{pmatrix}",
             "مثال ۳: جمع با بردار صفر"),
            ((5, -2), (-5, 2), (0, 0),
             r"\vec A + \vec B = \begin{pmatrix}5\\-2\end{pmatrix}"
             r"+\begin{pmatrix}-5\\2\end{pmatrix}"
             r"=\begin{pmatrix}0\\0\end{pmatrix},"
             r"\qquad \vec A + (-\vec B) = \vec A - \vec B = 0",
             "مثال ۴: جمع دو بردار قرینه"),
        ]
        for a, b, r, f, title in examples:
            self.show_example(
                "۱. جمع بردارها", title, [a, b], r, f,
                operation="add", duration=2
            )

    # ---------- 2. Subtraction ----------
    def subtraction_examples(self):
        examples = [
            ((2, 4), (2, 1), (0, 3),
             r" \vec A + (-\vec B) = \begin{pmatrix}2\\4\end{pmatrix}"
             r"+\begin{pmatrix}-2\\-1\end{pmatrix}"
             r"=\begin{pmatrix}0\\3\end{pmatrix}",
             "مثال ۱: تفریق دو بردار مثبت"),
            ((5, 3), (-2, 4), (7, -1),
             r"\vec A - \vec B = \begin{pmatrix}5\\3\end{pmatrix}"
             r"-\begin{pmatrix}-2\\4\end{pmatrix}"
             r"=\begin{pmatrix}7\\-1\end{pmatrix}",
             "مثال ۲: تفریق بردار دارای مؤلفهٔ منفی"),
            ((-4, -6), (2, -3), (-6, -3),
             r"\vec A - \vec B = \begin{pmatrix}-4\\-6\end{pmatrix}"
             r"-\begin{pmatrix}2\\-3\end{pmatrix}"
             r"=\begin{pmatrix}-6\\-3\end{pmatrix}",
             "مثال ۳: تفریق دو بردار با مؤلفه‌های منفی"),
            ((9, -2), (9, -2), (0, 0),
             r"\vec A - \vec B = \begin{pmatrix}9\\-2\end{pmatrix}"
             r"-\begin{pmatrix}9\\-2\end{pmatrix}"
             r"=\begin{pmatrix}0\\0\end{pmatrix}",
             "مثال ۴: تفریق دو بردار مساوی"),
        ]
        for a, b, r, f, title in examples:
            self.show_example(
                "۲. تفریق بردارها", title, [a, b], r, f,
                operation="subtract", duration=2
            )

    # ---------- 3. Scalar multiplication ----------
    def scalar_examples(self):
        examples = [
            ((6, 4), (18, 12), 3,
             r"3\begin{pmatrix}6\\4\end{pmatrix}"
             r"=\begin{pmatrix}18\\12\end{pmatrix}",
             "مثال ۱: ضریب مثبت؛ جهت بردار ثابت می‌ماند"),
            ((3, -5), (-6, 10), -2,
             r"-2\begin{pmatrix}3\\-5\end{pmatrix}"
             r"=\begin{pmatrix}-6\\10\end{pmatrix}",
             "مثال ۲: ضریب منفی؛ جهت بردار معکوس می‌شود"),
        ]
        for a, r, k, f, title in examples:
            self.show_example(
                "۳. ضرب عدد در بردار", title, [a], r, f,
                operation="scalar", scalar=k, duration=2.5
            )

    # ---------- 4. Unit circle ----------
    def unit_circle_examples(self):
        h = self.heading(
            "۴. سینوس و کسینوس در دایرهٔ مثلثاتی",
            "مختصات نقطه روی دایرهٔ واحد برابر (cos θ, sin θ) است"
        )
        plane = NumberPlane(
            x_range=[-1.6, 1.6, 0.5],
            y_range=[-1.5, 1.5, 0.5],
            x_length=6.0,
            y_length=5.625,
            background_line_style={
                "stroke_color": GRID, "stroke_width": 1,
                "stroke_opacity": 0.7
            },
            axis_config={"stroke_color": AXIS, "stroke_width": 2.5},
            x_axis_config={"include_numbers": False},
            y_axis_config={"include_numbers": False},
        ).shift(LEFT * 2.65 + DOWN * 0.25)

        circle = Circle(radius=plane.x_length / 3.2, color=BLUE, stroke_width=4)
        circle.move_to(plane.c2p(0, 0))
        # Use plane's coordinate conversion for the actual unit circle.
        circle = ParametricFunction(
            lambda t: plane.c2p(np.cos(t), np.sin(t)),
            t_range=[0, TAU],
            color=BLUE,
            stroke_width=4,
        )
        xlab = MathTex("x", color=INK).next_to(plane.x_axis.get_end(), DOWN)
        ylab = MathTex("y", color=INK).next_to(plane.y_axis.get_end(), LEFT)
        self.play(FadeIn(h), Create(plane), Create(circle), FadeIn(xlab), FadeIn(ylab))

        # Formula panel is on the right, separate from the coordinate axes.
        formula = MathTex(
            r"P(\theta)=\begin{pmatrix}\cos\theta\\\sin\theta\end{pmatrix}",
            color=INK, font_size=34
        ).move_to(RIGHT * 3.25 + UP * 1.8)
        fbg = BackgroundRectangle(formula, color=BG, fill_opacity=0.98, buff=0.16)
        self.play(FadeIn(VGroup(fbg, formula)))

        angles = [
            (0, r"0^\circ", r"(1,0)", r"\cos 0^\circ=1,\quad \sin 0^\circ=0"),
            (30, r"30^\circ", r"(\frac{\sqrt3}{2},\frac12)",
             r"\cos 30^\circ=\frac{\sqrt3}{2},\quad \sin 30^\circ=\frac12"),
            (90, r"90^\circ", r"(0,1)", r"\cos 90^\circ=0,\quad \sin 90^\circ=1"),
            (180, r"180^\circ", r"(-1,0)", r"\cos 180^\circ=-1,\quad \sin 180^\circ=0"),
            (270, r"270^\circ", r"(0,-1)", r"\cos 270^\circ=0,\quad \sin 270^\circ=-1"),
            (360, r"0^\circ", r"(1,0)", r"\cos 360^\circ = \cos 0^\circ = 1,\quad \sin 360^\circ = \sin 0^\circ=0"),
        ]

        radius_line = None
        point = None
        projection_x = None
        projection_y = None
        angle_arc = None
        angle_label = None
        value = None
        for deg, angle_tex, coord_tex, trig_tex in angles:
            theta = DEGREES * deg
            x, y = np.cos(theta), np.sin(theta)
            p = plane.c2p(x, y)

            new_radius = Arrow(
                plane.c2p(0, 0), p, buff=0, color=GREEN,
                stroke_width=6, max_tip_length_to_length_ratio=0.16
            )
            new_point = Dot(p, color=RED, radius=0.075)
            new_px = DashedLine(p, plane.c2p(x, 0), color=BLUE, stroke_width=3)
            new_py = DashedLine(p, plane.c2p(0, y), color=ORANGE, stroke_width=3)

            new_arc = Arc(
                radius=0.55, start_angle=0, angle=theta,
                arc_center=plane.c2p(0, 0), color=INK, stroke_width=2.5
            )
            new_angle = MathTex(r"\theta=" + angle_tex, color=INK, font_size=26)
            new_angle.move_to(plane.c2p(0.72, 0.35))
            new_angle_bg = BackgroundRectangle(
                new_angle, color=BG, fill_opacity=0.95, buff=0.05
            )
            new_angle_group = VGroup(new_angle_bg, new_angle)

            coord = MathTex(coord_tex, color=GREEN, font_size=29)
            coord.move_to(RIGHT * 3.35 + UP * 0.65)
            coord_bg = BackgroundRectangle(coord, color=BG, fill_opacity=0.98, buff=0.08)
            trig = MathTex(trig_tex, color=INK, font_size=25)
            trig.move_to(RIGHT * 3.35 + DOWN * 0.45)
            trig_bg = BackgroundRectangle(trig, color=BG, fill_opacity=0.98, buff=0.08)
            new_value = VGroup(coord_bg, coord, trig_bg, trig)

            if radius_line is None:
                self.play(
                    GrowArrow(new_radius), FadeIn(new_point),
                    Create(new_px), Create(new_py),
                    Create(new_arc), FadeIn(new_angle_group),
                    FadeIn(new_value)
                )
            else:
                self.play(
                    Transform(radius_line, new_radius),
                    Transform(point, new_point),
                    Transform(projection_x, new_px),
                    Transform(projection_y, new_py),
                    Transform(angle_arc, new_arc),
                    Transform(angle_label, new_angle_group),
                    Transform(value, new_value),
                    run_time=1.2
                )
            radius_line = new_radius if radius_line is None else radius_line
            point = new_point if point is None else point
            projection_x = new_px if projection_x is None else projection_x
            projection_y = new_py if projection_y is None else projection_y
            angle_arc = new_arc if angle_arc is None else angle_arc
            angle_label = new_angle_group if angle_label is None else angle_label
            value = new_value if value is None else value
            self.wait(1.4)

        self.play(FadeOut(VGroup(
            h, plane, circle, xlab, ylab, fbg, formula, radius_line, point,
            projection_x, projection_y, angle_arc, angle_label, value
        )))
