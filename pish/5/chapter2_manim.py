"""فصل ۲: حرکت یک‌بعدی  (Manim Community + XeLaTeX)
اجرا:  manim -pqh chapter2_manim.py -a
"""

from manim import *
import numpy as np

FONT = "Vazirmatn"  # هر فونت فارسی نصب‌شده، مثلا "XB Niloofar"

# قالب فرمول‌ها
config.tex_template = TexTemplate(tex_compiler="xelatex", output_format=".xdv")

# قالب متن فارسی (xepersian باید آخرین بسته باشد)
FA = TexTemplate(
    tex_compiler="xelatex",
    output_format=".xdv",
    preamble=r"""
\usepackage{amsmath,amssymb}
\usepackage{xepersian}
\settextfont{%s}
"""
    % FONT,
)


def fa(text, size=34, **kw):
    return Tex(text, tex_template=FA, font_size=size, **kw)


def readout(label, getter, color=WHITE):
    """برچسب لاتین + عدد متغیر"""
    name = MathTex(label, color=color, font_size=34)
    num = DecimalNumber(getter(), num_decimal_places=2, color=color, font_size=34)
    num.add_updater(lambda m: m.set_value(getter()).next_to(name, RIGHT))
    num.update()
    return VGroup(name, num)


class S1_Velocity(Scene):
    def construct(self):
        f = lambda t: 2 * t**3 - t**2 + 4
        title = fa("سرعت متوسط و لحظه‌ای (مثال ۲--۱)", 40).to_edge(UP)
        ax = (
            Axes(
                x_range=[0, 5, 1],
                y_range=[0, 240, 40],
                x_length=8,
                y_length=5,
                axis_config={"include_numbers": True},
            )
            .to_edge(LEFT)
            .shift(DOWN * 0.4)
        )
        curve = ax.plot(f, color=BLUE)
        t1, dt = 2, ValueTracker(2)
        slope = lambda: (f(t1 + dt.get_value()) - f(t1)) / dt.get_value()

        def line(k, color):
            p = lambda t: ax.c2p(t, f(t1) + k * (t - t1))
            return Line(p(1.7), p(4.3), color=color)

        secant = always_redraw(lambda: line(slope(), ORANGE))
        tangent = DashedVMobject(line(6 * t1**2 - 2 * t1, GREEN))
        A = Dot(ax.c2p(t1, f(t1)), color=ORANGE)
        B = always_redraw(
            lambda: Dot(
                ax.c2p(t1 + dt.get_value(), f(t1 + dt.get_value())), color=ORANGE
            )
        )

        info = (
            VGroup(
                MathTex("x=2t^3-t^2+4", font_size=34),
                readout(r"\Delta t=", dt.get_value),
                readout(r"\bar v=", slope, ORANGE),
                MathTex("v(2)=20", color=GREEN, font_size=34),
            )
            .arrange(DOWN, aligned_edge=LEFT, buff=0.4)
            .move_to(RIGHT * 4.6)
        )

        self.play(Write(title), Create(ax))
        self.play(Create(curve), FadeIn(info))
        self.play(FadeIn(A, B), Create(secant))
        self.wait()
        self.play(dt.animate.set_value(0.01), run_time=7)
        self.play(Create(tangent))
        self.play(
            Write(fa(r"خط قاطع به خط مماس تبدیل شد", 30).next_to(info, DOWN, buff=0.6))
        )
        self.wait(2)


class S2_Trains(Scene):
    def construct(self):
        # لحظه‌های برگشت پرنده
        times, places, d = [0.0], [0.0], 1
        while 1 - times[-1] > 1e-3:
            t, p = times[-1], places[-1]
            tau = (80 - p + 60 * t) / 100 if d == 1 else (p + 60 * t) / 100
            times.append(tau)
            places.append(p + d * 60 * (tau - t))
            d = -d
        times.append(1.0)
        places.append(40.0)

        t = ValueTracker(0)
        X = lambda km: np.array([-6 + 0.15 * km, -1, 0])
        train = lambda c: Rectangle(width=0.8, height=0.5, color=c, fill_opacity=1)
        left, right = train(BLUE), train(TEAL)
        left.add_updater(
            lambda m: m.move_to(X(40 * t.get_value()) + LEFT * 0.4 + UP * 0.25)
        )
        right.add_updater(
            lambda m: m.move_to(X(80 - 40 * t.get_value()) + RIGHT * 0.4 + UP * 0.25)
        )
        bird = Dot(radius=0.12, color=ORANGE)
        bird.add_updater(
            lambda m: m.move_to(X(np.interp(t.get_value(), times, places)) + UP)
        )

        title = fa("دو قطار و پرنده (مثال ۲--۲)", 40).to_edge(UP)
        info = (
            VGroup(
                readout(r"t\,(h)=", t.get_value),
                readout(r"d_{bird}\,(km)=", lambda: 60 * t.get_value(), ORANGE),
            )
            .arrange(DOWN, buff=0.4)
            .move_to(UP * 1.6)
        )

        self.play(Write(title))
        self.add(Line(X(0), X(80)), left, right, bird, info)
        self.wait()
        self.play(t.animate.set_value(1), run_time=10, rate_func=linear)
        self.play(Write(MathTex(r"x = 60\times 1 = 60\ \mathrm{km}").shift(DOWN * 2.5)))
        self.wait(2)


class S3_ConstantAcceleration(Scene):
    def construct(self):
        self.add(fa("حرکت با شتاب ثابت", 40).to_edge(UP))
        self.case(4, 2, x_range=[0, 60, 10], v_range=[0, 16, 4])
        self.case(12, -4, x_range=[0, 20, 5], v_range=[-12, 12, 4])

    def case(self, v0, a, x_range, v_range):
        t = ValueTracker(0)
        x = lambda s: v0 * s + 0.5 * a * s**2
        v = lambda s: v0 + a * s
        road = NumberLine(x_range=x_range, length=11, include_numbers=True).shift(
            UP * 1.6
        )
        car = Rectangle(width=0.7, height=0.35, color=BLUE, fill_opacity=1)
        car.add_updater(lambda m: m.move_to(road.n2p(x(t.get_value())) + UP * 0.35))

        def graph(rng, func, color, label, pos):
            ax = Axes(
                x_range=[0, 6, 1],
                y_range=rng,
                x_length=5,
                y_length=3,
                axis_config={"include_numbers": True, "font_size": 24},
            ).move_to(pos)
            name = MathTex(label, color=color, font_size=34).next_to(ax, UP, buff=0.1)
            trace = always_redraw(
                lambda: ax.plot(
                    func, x_range=[0, max(t.get_value(), 1e-3)], color=color
                )
            )
            return VGroup(ax, name), trace

        gx, cx = graph(x_range, x, BLUE, "x(t)", LEFT * 3.4 + DOWN * 1.6)
        gv, cv = graph(v_range, v, ORANGE, "v(t)", RIGHT * 3.4 + DOWN * 1.6)
        data = MathTex(
            rf"v_0={v0}\ \mathrm{{m/s}},\quad a={a}\ \mathrm{{m/s^2}}", font_size=34
        ).shift(UP * 2.7)
        group = [road, car, gx, gv, data, cx, cv]
        self.add(*group)
        self.wait()
        self.play(t.animate.set_value(6), run_time=6, rate_func=linear)
        self.wait(2)
        self.remove(*group)


class S4_FreeFall(Scene):
    def construct(self):
        self.add(fa("سقوط آزاد (مثال ۲--۶)", 36).to_corner(UR))
        Y = lambda m: 2.0 - 0.1 * m  # پایین مثبت

        water = Rectangle(
            width=4, height=3.92, stroke_width=0, fill_color=BLUE, fill_opacity=0.3
        )
        water.move_to([-4, (Y(4.9) + Y(44.1)) / 2, 0])
        board = Line([-6, Y(0), 0], [-4.5, Y(0), 0])
        bed = Line([-6, Y(44.1), 0], [-2, Y(44.1), 0], stroke_width=8)
        ax = Axes(
            x_range=[0, 5, 1],
            y_range=[-20, 40, 10],
            x_length=6,
            y_length=5,
            axis_config={"include_numbers": True, "font_size": 24},
        ).shift(RIGHT * 2.5 + DOWN * 0.6)
        label = MathTex("v(t)", color=ORANGE).next_to(ax, UP, buff=0.1)
        self.add(board, bed, water, ax, label)

        def drop(y, v):
            t = ValueTracker(0)
            ball = Dot(radius=0.14, color=ORANGE)
            ball.add_updater(lambda m: m.move_to([-4, Y(y(t.get_value())), 0]))
            trace = always_redraw(
                lambda: ax.plot(
                    v,
                    x_range=[0, max(t.get_value(), 1e-3), 0.02],
                    color=ORANGE,
                    use_smoothing=False,
                )
            )
            self.add(ball, trace)
            self.wait()
            self.play(t.animate.set_value(5), run_time=5, rate_func=linear)
            return ball, trace

        # الف) با آب
        objs = drop(
            lambda s: 4.9 * s**2 if s < 1 else 4.9 + 9.8 * (s - 1),
            lambda s: 9.8 * min(s, 1),
        )
        res = MathTex(r"h=9.8\times 4=39.2\ \mathrm{m}", font_size=34).to_edge(
            DOWN, buff=0.2
        )
        self.play(Write(res))
        self.wait(2)
        self.remove(*objs, water, res)

        # ج) بدون آب
        drop(lambda s: -15.68 * s + 4.9 * s**2, lambda s: -15.68 + 9.8 * s)
        self.play(
            Write(
                MathTex(r"v_0=-15.68\ \mathrm{m/s}", font_size=34).to_edge(
                    DOWN, buff=0.2
                )
            )
        )
        self.wait(2)
