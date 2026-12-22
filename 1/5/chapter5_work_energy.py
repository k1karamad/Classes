# -*- coding: utf-8 -*-
"""
فصل ۵ — کار، انرژی و پایستگی انرژی
(بر اساس «مبانی فیزیک مکانیک و گرما» — دکتر بهنام‌فر، صفحه‌های ۹۱ تا ۹۹)

صحنه‌ها به ترتیب تدریس:
    1. Intro                 مقدمه: کار در زبان روزمره و در فیزیک
    2. ConstantForceWork     ۵-۲ کار نیروی ثابت و علامت کار
    3. Example5_1            مثال ۵-۱: کشیدن جسم با سرعت ثابت روی سطح با اصطکاک
    4. WorkIn3D              کار نیروی ثابت در سه بعد (ضرب نرده‌ای)
    5. VariableForce1D       ۵-۳ کار نیروی متغیر: مجموع ریمان و انتگرال
    6. Example5_2_Spring     مثال ۵-۲: کار فنر = ½Kx²
    7. Example5_3_Pendulum   ۵-۴ و مثال ۵-۳: کار نیروی متغیر روی آونگ = mgh
    8. WorkEnergyTheorem     ۵-۵ قضیه کار-انرژی
    9. Example5_4_Incline    مثال ۵-۴: سطح شیب‌دار و فنر
    10. Summary               جمع‌بندی فرمول‌ها

اجرا:
    manim -pql chapter5_work_energy.py Example5_1      # پیش‌نمایش سریع
    manim -qh  chapter5_work_energy.py Example5_1      # کیفیت 1080p
    manim -qh -a chapter5_work_energy.py               # همه صحنه‌ها

پیش‌نیازها: manim (Community v0.18+)، یک توزیع LaTeX، و فونت فارسی Vazirmatn
(https://github.com/rastikerdar/vazirmatn). اگر فونت دیگری دارید، FA_FONT را عوض کنید.
"""

from manim import *
import numpy as np

FA_FONT = "Vazirmatn"
config.background_color = "#111827"

# رنگ‌های ثابت برای هر نوع کمیت (در همه صحنه‌ها یکسان)
C_FORCE = YELLOW
C_DISP = BLUE_C
C_FRIC = RED_C
C_NORMAL = GREEN_C
C_WEIGHT = PURPLE_B
C_WORK = ORANGE
C_K = TEAL_C


# ----------------------------------------------------------------- ابزارها
def fa(text, size=30, color=WHITE, bold=False):
    """متن فارسی (راست‌به‌چپ) با فونت Vazirmatn.
    از MarkupText استفاده می‌شود چون Text در manim بخشی از رشته‌های فارسیِ
    دارای خط تیره (مثل «مثال ۵-۱») را حذف می‌کند."""
    safe = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return MarkupText(
        safe, font=FA_FONT, font_size=size, color=color, weight=BOLD if bold else NORMAL
    )


def title_bar(text, sub=None):
    t = fa(text, 38, YELLOW, bold=True).to_edge(UP, buff=0.35)
    line = Line(LEFT, RIGHT, color=YELLOW, stroke_width=2)
    line.set_width(t.width + 0.6).next_to(t, DOWN, buff=0.12)
    g = VGroup(t, line)
    if sub:
        s = fa(sub, 22, GREY_B).next_to(line, DOWN, buff=0.12)
        g.add(s)
    return g


def block(label="m", side=0.9, color=BLUE_E):
    sq = Square(
        side, fill_color=color, fill_opacity=1, stroke_color=WHITE, stroke_width=2
    )
    lab = MathTex(label, font_size=34).move_to(sq)
    return VGroup(sq, lab)


def note_box(mob, color=GREY_B):
    box = SurroundingRectangle(mob, color=color, buff=0.2, corner_radius=0.12)
    return VGroup(box, mob)


def spring_points(start, end, coils=9, amp=0.18):
    """نقاط یک فنر زیگزاگی بین start و end."""
    start, end = np.array(start), np.array(end)
    d = end - start
    L = np.linalg.norm(d)
    u = d / L if L > 1e-6 else RIGHT
    n = np.array([-u[1], u[0], 0])
    lead = 0.12 * L
    pts = [start, start + u * lead]
    k = coils * 2
    for i in range(1, k):
        p = start + u * (lead + (L - 2 * lead) * i / k) + n * amp * (1 if i % 2 else -1)
        pts.append(p)
    pts += [end - u * lead, end]
    return pts


def spring(start, end, coils=9, amp=0.18, color=GREY_A):
    return VMobject(color=color, stroke_width=3).set_points_as_corners(
        spring_points(start, end, coils, amp)
    )


def safe_arrow(start, end, color, **kw):
    """فلشی که اگر طولش صفر شود خطا نمی‌دهد."""
    if np.linalg.norm(np.array(end) - np.array(start)) < 0.05:
        return VMobject()
    return Arrow(start, end, buff=0, color=color, **kw)


def ground(width=12, y=-1.0):
    g = Line([-width / 2, y, 0], [width / 2, y, 0], color=GREY_B)
    hatch = VGroup(
        *[
            Line([x, y, 0], [x - 0.2, y - 0.2, 0], color=GREY_D, stroke_width=2)
            for x in np.arange(-width / 2 + 0.2, width / 2, 0.35)
        ]
    )
    return VGroup(g, hatch)


# ============================================================== ۱. مقدمه
class Intro(Scene):
    def construct(self):
        num = Text("۵", font=FA_FONT, font_size=160, color=YELLOW, weight=BOLD)
        name = VGroup(
            fa("کار، انرژی", 56, bold=True), fa("و پایستگی انرژی", 56, bold=True)
        ).arrange(DOWN, aligned_edge=RIGHT)
        head = VGroup(name, num).arrange(RIGHT, buff=0.5)
        self.play(FadeIn(num, scale=1.5), Write(name), run_time=2)
        self.wait()
        self.play(head.animate.scale(0.45).to_corner(UR))

        # کسی وزنه‌ای را بالای سر نگه داشته: خسته می‌شود ولی کار فیزیکی صفر است
        floor = Line(LEFT * 5, RIGHT * 5, color=GREY_B).shift(DOWN * 2.5)
        body = (
            VGroup(
                Circle(0.3, color=WHITE).shift(UP * 0.9),
                Line(UP * 0.6, DOWN * 0.6),
                Line(DOWN * 0.6, DOWN * 1.5 + LEFT * 0.35),
                Line(DOWN * 0.6, DOWN * 1.5 + RIGHT * 0.35),
                Line(UP * 0.4, UP * 1.6 + LEFT * 0.4),
                Line(UP * 0.4, UP * 1.6 + RIGHT * 0.4),
            )
            .set_stroke(WHITE, 4)
            .shift(LEFT * 3 + DOWN * 1.0)
        )
        weight = Rectangle(
            width=1.4, height=0.35, fill_color=GREY, fill_opacity=1, stroke_color=WHITE
        ).next_to(body, UP, buff=-0.05)
        self.play(Create(floor), Create(body), FadeIn(weight))

        q = fa("آیا این وزنه‌بردار «کار» انجام می‌دهد؟", 32).shift(RIGHT * 2.2 + UP * 1.2)
        self.play(Write(q))
        self.wait()
        a1 = fa("در زبان روزمره: بله، خسته می‌شود!", 26, GREY_B).next_to(
            q, DOWN, buff=0.5
        )
        a2 = fa("در فیزیک: خیر، چون جابه‌جایی صفر است.", 26, C_WORK).next_to(
            a1, DOWN, buff=0.3
        )
        self.play(FadeIn(a1, shift=UP * 0.2))
        self.wait()
        self.play(FadeIn(a2, shift=UP * 0.2))
        eq = MathTex(
            r"\Delta \vec r = 0 \;\Rightarrow\; W = 0", color=C_WORK, font_size=44
        ).next_to(a2, DOWN, buff=0.4)
        self.play(Write(eq))
        self.wait(1.5)

        self.play(*[FadeOut(m) for m in [body, weight, floor, q, a1, a2, eq]])
        idea = VGroup(
            fa(
                "کار = نیرویی که به یک جسم وارد می‌شود و آن را در مسیر مشخصی جابه‌جا می‌کند",
                30,
            ),
            fa("تا زمانی که جابه‌جایی انجام نشود، کاری انجام نشده است.", 30, C_WORK),
            fa("انرژی جنبشی ← وابسته به حرکت", 28, C_K),
            # fa("انرژی پتانسیل ← وابسته به پیکربندی (گرانشی، کشسانی)", 28, C_NORMAL),
        ).arrange(DOWN, buff=0.4)
        for m in idea:
            self.play(FadeIn(m, shift=LEFT * 0.3), run_time=0.8)
        self.wait(2)


# ======================================================= ۲. کار نیروی ثابت
class ConstantForceWork(Scene):
    def construct(self):
        self.add(title_bar("۵-۲  کار نیروی ثابت"))
        g = ground(12, -1.5)
        self.play(Create(g))

        theta = ValueTracker(30 * DEGREES)
        pos = ValueTracker(-4.5)
        F_len = 2.2
        b = block("M")
        b.add_updater(lambda m: m.move_to([pos.get_value(), -1.05, 0]))

        def F_arrow():
            c = b.get_center()
            th = theta.get_value()
            return Arrow(
                c,
                c + F_len * np.array([np.cos(th), np.sin(th), 0]),
                buff=0,
                color=C_FORCE,
                stroke_width=6,
            )

        def Fx_arrow():
            c = b.get_center()
            return safe_arrow(
                c, c + F_len * np.cos(theta.get_value()) * RIGHT, C_FRIC, stroke_width=5
            )

        def ang_arc():
            th = theta.get_value()
            if th < 0.03:
                return VMobject()
            return Arc(0.6, 0, th, arc_center=b.get_center(), color=WHITE)

        Fa = always_redraw(F_arrow)
        Fx = always_redraw(Fx_arrow)
        arc = always_redraw(ang_arc)
        F_lab = always_redraw(
            lambda: MathTex(r"\vec F", color=C_FORCE).next_to(Fa.get_end(), UR, 0.1)
        )
        th_lab = always_redraw(
            lambda: MathTex(r"\theta", font_size=32).move_to(
                b.get_center()
                + 0.85
                * np.array(
                    [np.cos(theta.get_value() / 2), np.sin(theta.get_value() / 2), 0]
                )
            )
        )
        self.play(FadeIn(b), run_time=1)
        self.add(Fa, arc, F_lab, th_lab)
        self.play(FadeIn(Fa), FadeIn(arc), FadeIn(F_lab), FadeIn(th_lab))
        self.wait()

        eq1 = MathTex(r"W = F\,x", font_size=48).to_edge(LEFT).shift(UP * 1.6)
        c1 = fa("نیرو هم‌جهت با حرکت", 24, GREY_B).next_to(eq1, DOWN, aligned_edge=LEFT)
        self.play(Write(eq1), FadeIn(c1))

        # self.play(Create(Fx))
        # Fx_lab = always_redraw(lambda: MathTex(r"F\cos\theta", color=C_FRIC, font_size=30)
        #                     .next_to(Fx.get_end() if len(Fx.points) else b.get_right(), DOWN, 0.15))
        # self.add(Fx_lab)
        note = fa("فقط مؤلفه نیرو در امتداد جابه‌جایی کار انجام می‌دهد", 26, C_FRIC)
        note.next_to(title_bar("x"), DOWN, buff=0.4).shift(DOWN * 0.3)
        self.play(FadeIn(note))

        # جابه‌جایی
        start = b.get_center()
        self.play(pos.animate.set_value(0.5), run_time=2.5, rate_func=smooth)
        disp = DoubleArrow(
            start + DOWN * 0.9,
            b.get_center() + DOWN * 0.9,
            buff=0,
            color=C_DISP,
            tip_length=0.2,
        )
        x_lab = MathTex("x", color=C_DISP).next_to(disp, DOWN, 0.1)
        self.play(GrowFromCenter(disp), Write(x_lab))

        eq2 = MathTex(
            r"W", "=", r"F\,x\cos\theta", "=", r"\vec F \cdot \vec x", font_size=48
        ).move_to(eq1, aligned_edge=LEFT)
        eq2[2].set_color(C_FRIC)
        self.play(FadeOut(c1), TransformMatchingTex(eq1, eq2))
        self.play(Circumscribe(eq2))
        self.wait()
        self.play(FadeOut(note), FadeOut(disp), FadeOut(x_lab))

        # علامت کار
        cos_row = VGroup(
            MathTex(r"\cos\theta =", font_size=40),
            DecimalNumber(0, num_decimal_places=2, font_size=40),
        )
        cos_row.arrange(RIGHT).next_to(eq2, DOWN, buff=0.5, aligned_edge=LEFT)
        cos_row[1].add_updater(lambda d: d.set_value(np.cos(theta.get_value())))
        sign = always_redraw(
            lambda: self.sign_text(theta.get_value()).next_to(
                cos_row, DOWN, 0.35, aligned_edge=LEFT
            )
        )
        self.play(FadeIn(cos_row), FadeIn(sign))
        for deg in [0, 60, 90, 135, 180]:
            self.play(theta.animate.set_value(deg * DEGREES), run_time=1.6)
            self.wait(0.8)

        examples = (
            VGroup(
                fa("θ = ۹۰°  ←  مثل نیروی عمودی سطح: کار صفر", 24, C_NORMAL),
                fa("θ = ۱۸۰°  ←  مثل نیروی اصطکاک: کار منفی", 24, C_FRIC),
            )
            .arrange(DOWN, aligned_edge=RIGHT)
            .to_edge(RIGHT)
            .shift(UP * 1.6)
        )
        self.play(FadeIn(examples, shift=LEFT * 0.3))
        self.wait()

        unit = note_box(
            VGroup(
                fa("یکای کار در SI: ژول (J) — در CGS: ارگ (erg)", 26),
                MathTex(
                    r"1\,\text{J} = 1\,\text{N}\cdot\text{m} = 10^{7}\,\text{erg}",
                    font_size=40,
                ),
            ).arrange(DOWN)
        ).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(unit, shift=UP * 0.3))
        self.wait(3)

    @staticmethod
    def sign_text(th):
        c = np.cos(th)
        if c > 0.02:
            return fa("W > 0  کار مثبت", 30, GREEN_C)
        if c < -0.02:
            return fa("W < 0  کار منفی", 30, RED_C)
        return fa("W = 0  بدون کار", 30, GREY_B)


# ============================================================= ۳. مثال ۵-۱
class Example5_1(Scene):
    def construct(self):
        self.add(
            title_bar(
                "مثال ۵-۱", "m = ۵ kg ،  θ = ۴۵° ،  μk = ۰٫۲ ،  سرعت ثابت ،  x = ۱۰ m"
            )
        )

        # ---- شکل الف: صحنه
        g = Line(LEFT * 6.5, RIGHT * 0.5, color=GREY_B).shift(UP * 0.2)
        s = ValueTracker(0)  # متر طی‌شده
        scale = 0.5  # واحد صفحه بر متر
        b = block("m", 0.8)
        b.add_updater(lambda m: m.move_to([-5.6 + scale * s.get_value(), 0.6, 0]))
        F = always_redraw(
            lambda: Arrow(
                b.get_center(),
                b.get_center() + 1.4 * np.array([np.cos(PI / 4), np.sin(PI / 4), 0]),
                buff=0,
                color=C_FORCE,
            )
        )
        Fl = always_redraw(
            lambda: MathTex(r"\vec F", color=C_FORCE, font_size=32).next_to(
                F.get_end(), RIGHT, 0.05
            )
        )
        self.play(Create(g), FadeIn(b))
        self.add(F, Fl)

        # ---- شکل ب: نمودار جسم آزاد
        c = np.array([3.6, 0.4, 0])
        fb = Square(0.8, fill_color=GREY_D, fill_opacity=1, stroke_color=WHITE).move_to(
            c
        )
        fbd = VGroup(
            fb,
            Arrow(c, c + UP * 1.4, buff=0, color=C_NORMAL),
            Arrow(c, c + DOWN * 1.6, buff=0, color=C_WEIGHT),
            Arrow(c, c + LEFT * 1.5, buff=0, color=C_FRIC),
            Arrow(
                c,
                c + 1.6 * np.array([np.cos(PI / 4), np.sin(PI / 4), 0]),
                buff=0,
                color=C_FORCE,
            ),
        )
        labels = VGroup(
            MathTex("N", color=C_NORMAL, font_size=32).next_to(
                fbd[1].get_end(), UP, 0.05
            ),
            MathTex("mg", color=C_WEIGHT, font_size=32).next_to(
                fbd[2].get_end(), DOWN, 0.05
            ),
            MathTex("f_k", color=C_FRIC, font_size=32).next_to(
                fbd[3].get_end(), LEFT, 0.05
            ),
            MathTex(r"\vec F", color=C_FORCE, font_size=32).next_to(
                fbd[4].get_end(), UR, 0.05
            ),
        )
        fbd_t = fa("نمودار جسم آزاد", 22, GREY_B).move_to(c + RIGHT * 1.9 + DOWN * 1.2)
        self.play(
            FadeIn(fbd_t), FadeIn(fb), *[GrowArrow(a) for a in fbd[1:]], FadeIn(labels)
        )
        self.wait()

        # ---- حل
        board_pos = DOWN * 2.2
        step1 = (
            VGroup(
                fa("سرعت ثابت ⟸ شتاب صفر ⟸ برایند نیروها صفر", 26),
                MathTex(
                    r"F\cos45^\circ = f_k \qquad N = mg - F\sin45^\circ", font_size=38
                ),
            )
            .arrange(DOWN, buff=0.25)
            .move_to(board_pos)
        )
        self.play(FadeIn(step1[0]))
        self.play(Write(step1[1]))
        self.wait(1.5)

        step2 = (
            VGroup(
                MathTex(
                    r"f_k=\mu_k N \;\Rightarrow\; F\cos45^\circ = \mu_k\,(mg-F\sin45^\circ)",
                    font_size=38,
                ),
                MathTex(
                    r"F=\frac{\mu_k mg}{\cos45^\circ+\mu_k\sin45^\circ}"
                    r"=\frac{(0.2)(5)(10)}{0.707+(0.2)(0.707)}\approx 12\ \text{N}",
                    font_size=38,
                ),
            )
            .arrange(DOWN, buff=0.3)
            .move_to(board_pos)
        )
        self.play(FadeOut(step1, shift=UP * 0.3))
        self.play(Write(step2[0]))
        self.play(Write(step2[1]))
        self.play(Circumscribe(step2[1][0][-4:], color=C_FORCE))
        self.wait(1.5)

        # ---- کار هر نیرو همراه با حرکت جسم
        self.play(FadeOut(step2, shift=UP * 0.3))
        Fval, fk = 12.0, 12.0 * np.cos(PI / 4)
        rows = VGroup()
        specs = [
            (r"W_F", lambda x: Fval * x * np.cos(PI / 4), C_FORCE),
            (r"W_{f_k}", lambda x: -fk * x, C_FRIC),
            (r"W_N", lambda x: 0.0, C_NORMAL),
            (r"W_{mg}", lambda x: 0.0, C_WEIGHT),
            (r"W_{\rm net}", lambda x: 0.0, WHITE),
        ]
        for tex, fn, col in specs:
            lab = MathTex(tex + "=", color=col, font_size=36)
            num = DecimalNumber(
                0, num_decimal_places=1, include_sign=True, font_size=36, color=col
            )
            unit = MathTex(r"\text{J}", font_size=36, color=col)
            row = VGroup(lab, num, unit).arrange(RIGHT, buff=0.15)
            num.add_updater(lambda d, fn=fn: d.set_value(fn(s.get_value())))
            rows.add(row)
        rows.arrange_in_grid(
            rows=2, cols=3, buff=(0.8, 0.3), cell_alignment=LEFT
        ).move_to(board_pos + UP * 0.1)
        s_row = VGroup(
            MathTex("x=", font_size=36, color=C_DISP),
            DecimalNumber(0, num_decimal_places=1, font_size=36, color=C_DISP),
            MathTex(r"\text{m}", font_size=36, color=C_DISP),
        ).arrange(RIGHT, buff=0.15)
        s_row[1].add_updater(lambda d: d.set_value(s.get_value()))
        s_row.next_to(rows, DOWN, buff=0.35)
        self.play(FadeIn(rows), FadeIn(s_row))
        self.play(s.animate.set_value(10), run_time=5, rate_func=linear)
        self.wait()

        concl = fa(
            "کار کل صفر است ⟸ سرعت ثابت ماند (هماهنگ با قضیه کار-انرژی)", 26, C_WORK
        )
        concl.to_edge(DOWN, buff=0.2)
        self.play(Indicate(rows[4]), FadeIn(concl))
        self.wait(3)


# ===================================================== ۴. کار در سه بعد
class WorkIn3D(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-50 * DEGREES, zoom=1.2)
        axes = ThreeDAxes(
            x_range=[0, 4],
            y_range=[0, 4],
            z_range=[0, 3],
            x_length=4,
            y_length=4,
            z_length=3,
        )
        labels = axes.get_axis_labels("x", "y", "z")
        title = title_bar("کار نیروی ثابت در سه بعد")
        self.add_fixed_in_frame_mobjects(title)
        self.play(Create(axes), FadeIn(labels))

        A = axes.c2p(1, 0.5, 0.5)
        B = axes.c2p(3, 2.5, 1.5)
        O = axes.c2p(0, 0, 0)
        r1 = Arrow3D(O, A, color=GREY_B)
        r2 = Arrow3D(O, B, color=GREY_B)
        dr = Arrow3D(A, B, color=C_DISP)
        Fv = Arrow3D(A, A + np.array([1.0, 0.5, 1.5]), color=C_FORCE)
        path = ParametricFunction(
            lambda t: A + (B - A) * t + np.array([0, 0, 0.6 * np.sin(PI * t)]),
            t_range=[0, 1],
            color=GREY_C,
        ).set_stroke(opacity=0.6)
        dotA, dotB = Dot3D(A, color=WHITE), Dot3D(B, color=WHITE)
        self.play(Create(r1), Create(r2), FadeIn(dotA), FadeIn(dotB))
        self.play(Create(path))
        self.play(Create(dr))
        self.play(Create(Fv))

        eqs = (
            VGroup(
                MathTex(
                    r"\vec F=F_x\hat i+F_y\hat j+F_z\hat k", color=C_FORCE, font_size=36
                ),
                MathTex(r"\Delta\vec r=\vec r_2-\vec r_1", color=C_DISP, font_size=36),
                MathTex(
                    r"W=\vec F\cdot\Delta\vec r=F\,\Delta r\cos\theta", font_size=38
                ),
                MathTex(r"=F_x\Delta x+F_y\Delta y+F_z\Delta z", font_size=38),
            )
            .arrange(DOWN, aligned_edge=LEFT)
            .to_corner(UL)
            .shift(DOWN * 1.2)
        )
        for e in eqs:
            self.add_fixed_in_frame_mobjects(e)
            self.play(Write(e), run_time=1)
        self.begin_ambient_camera_rotation(rate=0.15)
        self.wait(3)

        demo = (
            VGroup(
                fa("مثال عددی:", 26, C_WORK),
                MathTex(r"\vec F=(2,1,3)\,\text{N}", font_size=34),
                MathTex(r"\Delta\vec r=(2,2,1)\,\text{m}", font_size=34),
                MathTex(r"W=4+2+3=9\ \text{J}", font_size=38, color=C_WORK),
            )
            .arrange(DOWN, aligned_edge=RIGHT)
            .to_corner(DR)
            .shift(UP * 0.7)
        )
        self.add_fixed_in_frame_mobjects(demo)
        self.play(FadeIn(demo, shift=UP * 0.2))
        note = fa(
            "کار فقط به Δr بستگی دارد، نه به شکل مسیر (برای نیروی ثابت)", 24, GREY_B
        )
        note.to_edge(DOWN, buff=0.2)
        self.add_fixed_in_frame_mobjects(note)
        self.play(FadeIn(note))
        self.wait(5)
        self.stop_ambient_camera_rotation()


# ============================================= ۵. کار نیروی متغیر (یک‌بعدی)
def force_profile(x):
    """نیروی متغیر نمونه برای صحنه ۵-۳ (تابع سطح ماژول تا manim بتواند آن را کپی کند)."""
    return 1 + 0.9 * x - 0.07 * x**2


class VariableForce1D(Scene):
    F = staticmethod(force_profile)

    def construct(self):
        self.add(title_bar("۵-۳  کار نیروی متغیر (حالت یک‌بعدی)"))
        ax = Axes(
            x_range=[0, 6, 1],
            y_range=[0, 5, 1],
            x_length=6.8,
            y_length=3.6,
            axis_config={"include_tip": True, "color": GREY_B},
        ).shift(LEFT * 2.6 + DOWN * 0.15)
        xl = MathTex("x").next_to(ax.x_axis, RIGHT)
        yl = MathTex("F(x)").next_to(ax.y_axis, UP)
        graph = ax.plot(force_profile, x_range=[0, 5.8], color=C_FORCE, stroke_width=4)
        x1, x2 = 1, 5
        t1 = MathTex("x_1").next_to(ax.c2p(x1, 0), DOWN)
        t2 = MathTex("x_2").next_to(ax.c2p(x2, 0), DOWN)
        self.play(Create(ax), Write(xl), Write(yl))
        self.play(Create(graph), FadeIn(t1), FadeIn(t2))

        exact = 4 + 0.45 * 24 - 0.07 / 3 * 124
        panel = (
            VGroup(
                MathTex(r"\Delta W \approx F\,\Delta x", font_size=40),
                MathTex(r"W \approx \sum_{i=1}^{n} F(x_i)\,\Delta x", font_size=40),
            )
            .arrange(DOWN, buff=0.4)
            .to_edge(RIGHT, buff=0.5)
            .shift(UP * 1.0)
        )
        self.play(Write(panel[0]))

        sum_row = VGroup(
            MathTex(r"\textstyle\sum F\Delta x =", font_size=36),
            DecimalNumber(0, num_decimal_places=3, font_size=36, color=C_WORK),
        )
        sum_row.arrange(RIGHT).next_to(panel, DOWN, buff=0.6)
        n_row = VGroup(
            MathTex(r"\Delta x =", font_size=36),
            DecimalNumber(1, num_decimal_places=3, font_size=36),
        )
        n_row.arrange(RIGHT).next_to(sum_row, DOWN, buff=0.3)

        rects = None
        for i, dx in enumerate([1, 0.5, 0.25, 0.1, 0.05, 0.02]):
            new = ax.get_riemann_rectangles(
                graph,
                x_range=[x1, x2],
                dx=dx,
                input_sample_type="left",
                stroke_width=1 if dx > 0.05 else 0.3,
                fill_opacity=0.65,
                color=(BLUE_D, GREEN_D),
            )
            val = sum(self.F(x) * dx for x in np.arange(x1, x2 - 1e-9, dx))
            if rects is None:
                rects = new
                self.play(Create(rects), run_time=1.5)
                self.play(Write(panel[1]), FadeIn(sum_row), FadeIn(n_row))
                sum_row[1].set_value(val)
                n_row[1].set_value(dx)
            else:
                self.play(
                    Transform(rects, new),
                    sum_row[1].animate.set_value(val),
                    n_row[1].animate.set_value(dx),
                    run_time=1.3,
                )
            self.wait(0.6)

        integral = MathTex(
            r"W=\lim_{\Delta x\to 0}\sum F\,\Delta x=\int_{x_1}^{x_2}F(x)\,dx",
            font_size=40,
            color=C_WORK,
        )
        integral.to_edge(DOWN, buff=0.25).set_x(ax.get_center()[0])
        exact_row = MathTex(r"\int = %.3f" % exact, font_size=36, color=C_WORK).next_to(
            n_row, DOWN, buff=0.3
        )
        self.play(Write(integral))
        self.play(FadeIn(exact_row))
        area = ax.get_area(graph, x_range=[x1, x2], color=C_WORK, opacity=0.55)
        self.play(FadeOut(rects), FadeIn(area))
        msg = fa("کار = مساحت زیر نمودار نیرو-جابه‌جایی", 24, C_WORK).next_to(
            exact_row, DOWN, buff=0.35
        )
        msg.to_edge(RIGHT, buff=0.3)
        self.play(FadeIn(msg))
        self.wait(3)


# ===================================================== ۶. مثال ۵-۲: فنر
class Example5_2_Spring(Scene):
    def construct(self):
        self.add(
            title_bar(
                "مثال ۵-۲  کار نیروی فنر", "فنر به اندازه x فشرده و سپس رها می‌شود"
            )
        )
        y0 = 0.9
        wall = VGroup(
            Line([-6, y0 - 0.6, 0], [-6, y0 + 0.8, 0], stroke_width=6),
            *[
                Line([-6, y, 0], [-6.25, y - 0.2, 0], stroke_width=2)
                for y in np.arange(y0 - 0.5, y0 + 0.8, 0.25)
            ],
        )
        floor = Line([-6, y0 - 0.45, 0], [0.5, y0 - 0.45, 0], color=GREY_B)
        natural_x = -2.6  # مکان سمت چپ جسم در حالت عادی فنر (نقطه B)
        comp = ValueTracker(0)  # مقدار فشردگی بر حسب واحد صفحه
        Xmax = 2.0

        b = block("m", 0.8)
        b.add_updater(
            lambda m: m.move_to([natural_x - comp.get_value() + 0.4, y0 - 0.05, 0])
        )
        spr = always_redraw(lambda: spring([-6, y0 - 0.05, 0], b.get_left(), coils=10))
        Bmark = DashedLine(
            [natural_x, y0 - 0.6, 0], [natural_x, y0 + 0.6, 0], color=GREY_C
        )
        Bl = MathTex("B", font_size=32).next_to(Bmark, UP, 0.05)
        self.play(
            Create(wall),
            Create(floor),
            FadeIn(b),
            Create(spr),
            Create(Bmark),
            Write(Bl),
        )
        self.add(spr)

        # فشرده کردن
        self.play(comp.animate.set_value(Xmax), run_time=2)
        Al = MathTex("A", font_size=32).next_to(b, UP, 0.1)
        xarrow = DoubleArrow(
            [natural_x - Xmax, y0 - 0.75, 0],
            [natural_x, y0 - 0.75, 0],
            buff=0,
            color=C_DISP,
            tip_length=0.18,
        )
        xl = MathTex("x", color=C_DISP, font_size=32).next_to(xarrow, DOWN, 0.05)
        self.play(FadeIn(Al), GrowFromCenter(xarrow), Write(xl))

        Farr = always_redraw(
            lambda: safe_arrow(
                b.get_center(),
                b.get_center() + RIGHT * 0.9 * comp.get_value(),
                C_FORCE,
                stroke_width=6,
            )
        )
        Flab = always_redraw(
            lambda: (
                MathTex(r"F=Kx", color=C_FORCE, font_size=30).next_to(b, UP, 0.4)
                if comp.get_value() > 0.1
                else VMobject()
            )
        )
        self.add(Farr, Flab)
        hooke = MathTex(r"F = K\,x", font_size=44)
        hk = fa("قانون هوک — K: ثابت فنر", 24, GREY_B)
        VGroup(hooke, hk).arrange(DOWN).to_edge(RIGHT, buff=0.4).shift(UP * 1.0)
        self.play(Write(hooke), FadeIn(hk))
        self.wait()

        # نمودار F بر حسب فشردگی
        ax = Axes(
            x_range=[0, 2.4, 1],
            y_range=[0, 2.4, 1],
            x_length=4,
            y_length=3,
            axis_config={
                "include_tip": True,
                "include_numbers": False,
                "color": GREY_B,
            },
        )
        ax.to_corner(DL, buff=0.5).shift(RIGHT * 0.5)
        line = ax.plot(lambda s: s, x_range=[0, 2.2], color=C_FORCE)
        axl = VGroup(
            MathTex("s", font_size=30).next_to(ax.x_axis, RIGHT),
            MathTex("F", font_size=30).next_to(ax.y_axis, UP),
        )
        xt = MathTex("x", font_size=30).next_to(ax.c2p(Xmax, 0), DOWN)
        self.play(Create(ax), Create(line), FadeIn(axl), FadeIn(xt))

        # رها کردن: مساحتی که فنر از s = x تا s فعلی کار انجام داده
        def area():
            s_now = comp.get_value()
            if Xmax - s_now < 0.02:
                return VMobject()
            return Polygon(
                ax.c2p(s_now, 0),
                ax.c2p(Xmax, 0),
                ax.c2p(Xmax, Xmax),
                ax.c2p(s_now, s_now),
                fill_color=C_WORK,
                fill_opacity=0.6,
                stroke_width=0,
            )

        A = always_redraw(area)
        self.add(A)
        self.play(
            FadeOut(Al),
            comp.animate.set_value(0),
            run_time=2.5,
            rate_func=lambda t: 1 - np.cos(t * PI / 2),
        )
        b.clear_updaters()
        self.play(b.animate.shift(RIGHT * 2.5), run_time=1.2, rate_func=linear)

        result = (
            VGroup(
                MathTex(
                    r"W=\int_0^{x}K\,s\,ds=\tfrac12 K x^2", font_size=44, color=C_WORK
                ),
                fa("مساحت مثلث زیر نمودار F-s", 26, C_WORK),
                fa("همین مقدار کار برای فشردن یا کشیدن فنر لازم است", 22, GREY_B),
            )
            .arrange(DOWN, buff=0.25)
            .to_edge(RIGHT, buff=0.6)
            .shift(DOWN * 1.6)
        )
        self.play(Write(result[0]))
        self.play(FadeIn(result[1]), FadeIn(result[2]))
        self.wait(3)


# ================================================ ۷. مثال ۵-۳: آونگ و mgh
class Example5_3_Pendulum(Scene):
    def construct(self):
        self.add(
            title_bar(
                "۵-۴  کار نیروی متغیر (سه‌بعدی) — مثال ۵-۳",
                "آونگ به‌آرامی (با سرعت ثابت) با نیروی افقی F از A تا B بالا برده می‌شود",
            )
        )
        pivot = np.array([-3.2, 2.0, 0])
        L = 3.2
        th = ValueTracker(0.0)
        th0 = 55 * DEGREES

        def bob_pos():
            t = th.get_value()
            return pivot + L * np.array([np.sin(t), -np.cos(t), 0])

        ceiling = Line(pivot + LEFT * 0.8, pivot + RIGHT * 0.8, stroke_width=6)
        rope = always_redraw(lambda: Line(pivot, bob_pos(), color=GREY_A))
        bob = always_redraw(
            lambda: Circle(
                0.18, fill_color=BLUE_D, fill_opacity=1, color=WHITE
            ).move_to(bob_pos())
        )
        trail = ArcBetweenPoints(
            pivot + L * DOWN,
            pivot + L * np.array([np.sin(th0), -np.cos(th0), 0]),
            angle=th0,
            color=GREY_C,
        ).set_stroke(opacity=0.5)
        trail = DashedVMobject(trail, num_dashes=25)
        Apt = MathTex("A", font_size=32).next_to(pivot + L * DOWN, LEFT, 0.25)
        self.play(
            Create(ceiling), Create(rope), FadeIn(bob), FadeIn(Apt), Create(trail)
        )

        F = always_redraw(
            lambda: safe_arrow(
                bob_pos(),
                bob_pos() + RIGHT * 1.6 * np.tan(th.get_value()) / np.tan(th0),
                C_FORCE,
                stroke_width=5,
            )
        )
        T = always_redraw(
            lambda: Arrow(
                bob_pos(),
                bob_pos() + 0.9 * (pivot - bob_pos()) / L * 1.6,
                buff=0,
                color=C_NORMAL,
                stroke_width=5,
            )
        )
        W = always_redraw(
            lambda: Arrow(
                bob_pos(),
                bob_pos() + DOWN * 1.2,
                buff=0,
                color=C_WEIGHT,
                stroke_width=5,
            )
        )
        labs = always_redraw(
            lambda: VGroup(
                MathTex(r"\vec F", color=C_FORCE, font_size=30).next_to(
                    F.get_end() if len(F.points) else bob_pos(), RIGHT, 0.08
                ),
                MathTex(r"T", color=C_NORMAL, font_size=30).next_to(
                    T.get_end(), LEFT, 0.08
                ),
                MathTex(r"mg", color=C_WEIGHT, font_size=30).next_to(
                    W.get_end(), DOWN, 0.05
                ),
            )
        )
        self.add(F, T, W, labs)

        eqs = (
            VGroup(
                MathTex(r"\sum F_x = F - T\sin\theta = 0", font_size=34),
                MathTex(r"\sum F_y = T\cos\theta - mg = 0", font_size=34),
                MathTex(
                    r"\Rightarrow\; F = mg\tan\theta = mg\,\frac{dy}{dx}",
                    font_size=36,
                    color=C_FORCE,
                ),
            )
            .arrange(DOWN, aligned_edge=LEFT)
            .to_edge(RIGHT, buff=0.5)
            .shift(UP * 0.8)
        )
        self.play(th.animate.set_value(25 * DEGREES), run_time=2)
        for e in eqs:
            self.play(Write(e), run_time=1)
        msg = fa("F با θ تغییر می‌کند ⟸ نیروی متغیر", 24, C_FORCE).next_to(
            eqs, DOWN, buff=0.3
        )
        self.play(FadeIn(msg))

        # بالا بردن آرام تا B
        self.play(th.animate.set_value(th0), run_time=3, rate_func=linear)
        Bp = bob_pos()
        Bpt = MathTex("B", font_size=32).next_to(Bp, UP + RIGHT * 0.3, 0.15)
        hline = DashedLine(
            pivot + L * DOWN + LEFT * 0.4, [Bp[0] + 0.6, pivot[1] - L, 0], color=GREY_C
        )
        hbr = DoubleArrow(
            [Bp[0] + 0.5, pivot[1] - L, 0],
            [Bp[0] + 0.5, Bp[1], 0],
            buff=0,
            color=C_DISP,
            tip_length=0.15,
        )
        hl = MathTex("h", color=C_DISP, font_size=32).next_to(hbr, RIGHT, 0.08)
        self.play(FadeIn(Bpt), Create(hline), GrowFromCenter(hbr), Write(hl))

        self.play(FadeOut(eqs), FadeOut(msg))
        work = (
            VGroup(
                MathTex(
                    r"W=\int_A^B \vec F\cdot d\vec r=\int_A^B (F_x\,dx + F_y\,dy)",
                    font_size=34,
                ),
                MathTex(
                    r"F_y=0\;\Rightarrow\; W=\int_A^B mg\frac{dy}{dx}\,dx", font_size=34
                ),
                MathTex(r"W = mg\int_0^h dy = mgh", font_size=44, color=C_WORK),
            )
            .arrange(DOWN, aligned_edge=LEFT, buff=0.35)
            .to_edge(RIGHT, buff=0.4)
            .shift(UP * 0.6)
        )
        for e in work:
            self.play(Write(e), run_time=1.2)
        self.play(Circumscribe(work[2], color=C_WORK))
        tip = fa(
            "کار F فقط به ارتفاع h بستگی دارد، نه به شکل مسیر", 24, GREY_B
        ).next_to(work, DOWN, buff=0.4)
        self.play(FadeIn(tip))

        num = (
            VGroup(
                fa("مثال عددی:  m = ۲ kg ،  l = ۱٫۵ m ،  θ۰ = ۵۵°", 22, GREY_B),
                MathTex(
                    r"h=l(1-\cos\theta_0)\approx0.64\,\text{m},\quad W=mgh\approx12.8\,\text{J}",
                    font_size=32,
                ),
            )
            .arrange(DOWN)
            .to_edge(DOWN, buff=0.25)
        )
        self.play(FadeIn(num))
        self.wait(3)


# ================================================== ۸. قضیه کار-انرژی
class WorkEnergyTheorem(Scene):
    def construct(self):
        self.add(title_bar("۵-۵  قضیه کار-انرژی"))
        # ---- اثبات برای نیروی ثابت
        s1 = (
            VGroup(
                fa("نیروی برایند ثابت ⟸ شتاب ثابت:", 26),
                MathTex(
                    r"a=\frac{v-v_0}{t},\qquad x=\left(\frac{v+v_0}{2}\right)t",
                    font_size=40,
                ),
                MathTex(
                    r"W=Fx=ma\,x=m\left(\frac{v-v_0}{t}\right)\left(\frac{v+v_0}{2}\right)t",
                    font_size=40,
                ),
                MathTex(r"W=\tfrac12 mv^2-\tfrac12 mv_0^2", font_size=46, color=C_WORK),
            )
            .arrange(DOWN, buff=0.35)
            .shift(DOWN * 0.2)
        )
        for m in s1:
            self.play(
                FadeIn(m, shift=UP * 0.2) if isinstance(m, Text) else Write(m),
                run_time=1.2,
            )
        self.wait()
        K = MathTex(r"K=\tfrac12 mv^2", font_size=46, color=C_K)
        kt = fa("انرژی جنبشی", 28, C_K)
        kg = VGroup(kt, K).arrange(LEFT, buff=0.4).to_edge(DOWN, buff=0.6)
        self.play(FadeIn(kg))
        thm = MathTex(r"W_{\rm net}=K-K_0=\Delta K", font_size=56, color=YELLOW)
        self.play(FadeOut(s1[:3]), s1[3].animate.shift(UP * 2.2))
        thm.next_to(s1[3], DOWN, buff=0.6)
        self.play(TransformFromCopy(s1[3], thm))
        self.play(Circumscribe(thm))
        self.wait()

        # ---- نیروی متغیر
        self.play(
            FadeOut(s1[3]),
            FadeOut(kg),
            thm.animate.scale(0.7).to_corner(UR).shift(DOWN * 0.9),
        )
        var = (
            VGroup(
                fa("برای نیروی متغیر هم برقرار است:", 26),
                MathTex(
                    r"W=\int F\,dx=\int m\frac{dv}{dt}\,dx=\int m\frac{dv}{dx}\frac{dx}{dt}\,dx",
                    font_size=38,
                ),
                MathTex(
                    r"=m\int_{v_0}^{v} v\,dv=\tfrac12mv^2-\tfrac12mv_0^2=\Delta K",
                    font_size=38,
                ),
            )
            .arrange(DOWN, buff=0.35)
            .shift(UP * 0.3)
        )
        for m in var:
            self.play(Write(m) if not isinstance(m, Text) else FadeIn(m), run_time=1.3)
        self.wait(2)
        self.play(FadeOut(var))

        # ---- نمایش: کار انجام‌شده = افزایش K
        g = ground(11, -0.5)
        m, Fv, v0 = 2.0, 4.0, 1.0  # kg, N, m/s
        s = ValueTracker(0)
        b = block("m", 0.8)
        b.add_updater(lambda mob: mob.move_to([-4.5 + 0.8 * s.get_value(), -0.05, 0]))
        Fa = always_redraw(
            lambda: Arrow(
                b.get_right(), b.get_right() + RIGHT * 1.2, buff=0, color=C_FORCE
            )
        )
        params = (
            MathTex(r"m=2\,\text{kg},\;F=4\,\text{N},\;v_0=1\,\text{m/s}", font_size=32)
            .to_edge(LEFT)
            .shift(UP * 2.2)
        )
        self.play(Create(g), FadeIn(b), FadeIn(params))
        self.add(Fa)

        base = np.array([-4.5, -3.3, 0])
        sc = 0.12  # واحد صفحه بر ژول
        K0 = 0.5 * m * v0**2
        k0bar = Rectangle(
            width=0.8, height=K0 * sc, fill_color=C_K, fill_opacity=0.5, stroke_width=0
        )
        k0bar.move_to(base, aligned_edge=DOWN)
        Kbar = always_redraw(
            lambda: Rectangle(
                width=0.8,
                height=sc * (K0 + Fv * s.get_value()) + 1e-3,
                fill_color=C_K,
                fill_opacity=0.9,
                stroke_width=0,
            ).move_to(base + RIGHT * 1.6, aligned_edge=DOWN)
        )
        Wbar = always_redraw(
            lambda: Rectangle(
                width=0.8,
                height=sc * Fv * s.get_value() + 1e-3,
                fill_color=C_WORK,
                fill_opacity=0.9,
                stroke_width=0,
            ).move_to(base + RIGHT * 3.2 + UP * K0 * sc, aligned_edge=DOWN)
        )
        bl = VGroup(
            MathTex("K_0", color=C_K, font_size=30).next_to(base, DOWN, 0.1),
            MathTex("K", color=C_K, font_size=30).next_to(
                base + RIGHT * 1.6, DOWN, 0.1
            ),
            MathTex("K_0+W", color=C_WORK, font_size=30).next_to(
                base + RIGHT * 3.2, DOWN, 0.1
            ),
        )
        rd = (
            VGroup(
                VGroup(
                    MathTex("W=", font_size=34, color=C_WORK),
                    DecimalNumber(0, 1, font_size=34, color=C_WORK),
                ).arrange(RIGHT),
                VGroup(
                    MathTex(r"\Delta K=", font_size=34, color=C_K),
                    DecimalNumber(0, 1, font_size=34, color=C_K),
                ).arrange(RIGHT),
                VGroup(
                    MathTex("v=", font_size=34),
                    DecimalNumber(v0, 2, font_size=34),
                    MathTex(r"\text{m/s}", font_size=30),
                ).arrange(RIGHT),
            )
            .arrange(DOWN, aligned_edge=LEFT)
            .move_to(RIGHT * 3.3 + DOWN * 2.2)
        )
        rd[0][1].add_updater(lambda d: d.set_value(Fv * s.get_value()))
        rd[1][1].add_updater(lambda d: d.set_value(Fv * s.get_value()))
        rd[2][1].add_updater(
            lambda d: d.set_value(np.sqrt(v0**2 + 2 * Fv * s.get_value() / m))
        )
        self.play(FadeIn(k0bar), FadeIn(bl), FadeIn(rd))
        self.add(Kbar, Wbar, k0bar)
        self.play(s.animate.set_value(10), run_time=5, rate_func=lambda t: t**1.6)
        self.wait()
        self.play(*[FadeOut(x) for x in [g, b, Fa, params, k0bar, Kbar, Wbar, bl, rd]])

        # ---- نکته: حرکت دایره‌ای یکنواخت
        circ = Circle(1.8, color=GREY_C).shift(LEFT * 2.5 + DOWN * 0.6)
        ang = ValueTracker(0)
        p = lambda: (
            circ.get_center()
            + 1.8 * np.array([np.cos(ang.get_value()), np.sin(ang.get_value()), 0])
        )
        ball = always_redraw(lambda: Dot(p(), radius=0.14, color=C_K))
        vel = always_redraw(
            lambda: Arrow(
                p(),
                p()
                + 1.1
                * np.array([-np.sin(ang.get_value()), np.cos(ang.get_value()), 0]),
                buff=0,
                color=C_DISP,
            )
        )
        fc = always_redraw(
            lambda: Arrow(
                p(), p() + 0.9 * (circ.get_center() - p()) / 1.8, buff=0, color=C_FORCE
            )
        )
        self.play(Create(circ), FadeIn(ball))
        self.add(vel, fc)
        txt = (
            VGroup(
                fa("نکته: در حرکت دایره‌ای یکنواخت", 28),
                fa("نیروی مرکزگرا عمود بر سرعت است", 26, C_FORCE),
                MathTex(
                    r"\theta=90^\circ \Rightarrow W=0 \Rightarrow \Delta K = 0",
                    font_size=38,
                ),
                fa("فقط جهت سرعت عوض می‌شود، نه اندازه آن", 26, C_K),
            )
            .arrange(DOWN, buff=0.35)
            .shift(RIGHT * 3.0 + DOWN * 0.4)
        )
        self.play(
            ang.animate.set_value(2 * PI),
            FadeIn(txt, lag_ratio=0.3),
            run_time=4,
            rate_func=linear,
        )
        self.play(ang.animate.set_value(4 * PI), run_time=4, rate_func=linear)
        self.wait()


# ========================================= ۹. مثال ۵-۴: سطح شیب‌دار و فنر
class Example5_4_Incline(Scene):
    M, g, K, th, xc = 10.0, 10.0, 100.0, 30 * DEGREES, 2.0

    def construct(self):
        self.add(
            title_bar(
                "مثال ۵-۴",
                "M = ۱۰ kg ،  θ = ۳۰° ،  K = ۱۰۰ N/m ،  فشردگی فنر x = ۲ m ،  بدون اصطکاک",
            )
        )
        M, g, K, th, xc = self.M, self.g, self.K, self.th, self.xc
        x1 = K * xc**2 / (2 * M * g * np.sin(th))  # = 4 m
        x2 = x1 - xc  # = 2 m

        sc = 1.05  # واحد صفحه بر متر
        top = np.array([-6.0, 1.6, 0])
        d = np.array([np.cos(th), -np.sin(th), 0])  # جهت پایین شیب
        nrm = np.array([np.sin(th), np.cos(th), 0])  # عمود بر سطح
        s_end = x1 + 0.55  # انتهای سطح (دیوار فنر)
        bottom = top + d * sc * s_end
        incline = Polygon(
            top,
            bottom,
            [top[0], bottom[1], 0],
            color=GREY_B,
            fill_color=GREY_E,
            fill_opacity=0.6,
        )
        stopper = Line(bottom, bottom + nrm * 0.8, stroke_width=6)
        self.play(DrawBorderThenFill(incline), Create(stopper))
        tharc = Arc(0.7, PI - th, th, arc_center=bottom, color=WHITE)
        tl = MathTex(r"30^\circ", font_size=28).next_to(tharc, LEFT, 0.05)
        self.play(Create(tharc), FadeIn(tl))

        s = ValueTracker(0.0)  # مسافت طی‌شده (متر) — لبه جلویی جسم
        bs = 0.55

        def block_center(sv):
            return top + d * sc * sv - d * bs / 2 + nrm * bs / 2

        b = Square(bs, fill_color=BLUE_E, fill_opacity=1, stroke_color=WHITE).rotate(
            -th
        )
        b.add_updater(lambda m: m.move_to(block_center(s.get_value())))
        spr = always_redraw(
            lambda: spring(
                top + d * sc * max(s.get_value(), x2) + nrm * bs / 2,
                bottom + nrm * bs / 2,
                coils=8,
                amp=0.13,
            )
        )
        self.add(spr)
        self.play(FadeIn(b))

        # برچسب‌های A, B, C
        def mark(sv, name):
            p = top + d * sc * sv + nrm * (bs + 0.35)
            return MathTex(name, font_size=30).move_to(p)

        mA, mB, mC = mark(0, "A"), mark(x2, "B"), mark(x1, "C")
        self.play(FadeIn(mA), FadeIn(mB), FadeIn(mC))

        # ---- میله‌های انرژی
        base = np.array([2.2, -3.2, 0])
        jsc = 0.0105  # واحد صفحه بر ژول

        def bar(val, col, i):
            h = max(abs(val) * jsc, 1e-3)
            r = Rectangle(
                width=0.6, height=h, fill_color=col, fill_opacity=0.9, stroke_width=0
            )
            return r.move_to(
                base + RIGHT * 1.05 * i, aligned_edge=DOWN if val >= 0 else UP
            )

        Wg = lambda sv: M * g * np.sin(th) * sv
        Ws = lambda sv: -0.5 * K * max(sv - x2, 0) ** 2
        bars = always_redraw(
            lambda: VGroup(
                bar(Wg(s.get_value()), C_WEIGHT, 0),
                bar(Ws(s.get_value()), C_FORCE, 1),
                bar(Wg(s.get_value()) + Ws(s.get_value()), C_K, 2),
            )
        )
        axis = Line(base + LEFT * 0.5, base + RIGHT * 2.7, color=GREY_B)
        names = VGroup(
            MathTex(r"W_{g}", color=C_WEIGHT, font_size=28),
            MathTex(r"W_{\rm spring}", color=C_FORCE, font_size=28),
            MathTex(r"K", color=C_K, font_size=28),
        )
        for i, n in enumerate(names):
            n.move_to(base + RIGHT * 1.05 * i + UP * 2.4)
        readout = (
            VGroup(
                VGroup(
                    MathTex("s=", font_size=32),
                    DecimalNumber(0, 2, font_size=32),
                    MathTex(r"\text{m}", font_size=28),
                ).arrange(RIGHT, buff=0.1),
                VGroup(
                    MathTex("v=", font_size=32),
                    DecimalNumber(0, 2, font_size=32),
                    MathTex(r"\text{m/s}", font_size=28),
                ).arrange(RIGHT, buff=0.1),
            )
            .arrange(DOWN, aligned_edge=LEFT)
            .move_to(RIGHT * 5.6 + DOWN * 1.8)
        )
        readout[0][1].add_updater(lambda m: m.set_value(s.get_value()))
        readout[1][1].add_updater(
            lambda m: m.set_value(
                np.sqrt(max(2 * (Wg(s.get_value()) + Ws(s.get_value())) / M, 0))
            )
        )
        self.play(Create(axis), FadeIn(names), FadeIn(readout))
        self.add(bars)

        # ---- حرکت A → B → C
        self.play(
            s.animate.set_value(x2), run_time=2.5, rate_func=rate_functions.ease_in_quad
        )
        self.wait(0.5)
        self.play(
            s.animate.set_value(x1),
            run_time=2.5,
            rate_func=rate_functions.ease_out_sine,
        )
        self.wait()

        # ---- حل
        sol = (
            VGroup(
                fa("(الف) قضیه کار-انرژی از A تا C  (W_N = W_Mgcosθ = ۰):", 22),
                MathTex(r"(Mg\sin\theta)\,x_1-\tfrac12Kx^2=K_C-K_A=0", font_size=32),
                MathTex(
                    r"x_1=\frac{Kx^2}{2Mg\sin\theta}=\frac{(100)(2)^2}{2(10)(10)(\frac12)}=4\ \text{m}",
                    font_size=32,
                    color=C_WORK,
                ),
            )
            .arrange(DOWN, buff=0.2)
            .to_corner(UR)
            .shift(DOWN * 1.25 + LEFT * 0.1)
        )
        for m_ in sol:
            self.play(FadeIn(m_) if isinstance(m_, Text) else Write(m_), run_time=1.2)
        self.wait(2)
        solb = (
            VGroup(
                fa("(ب) از A تا B  با  x₂ = x₁ − x = ۲ m :", 22),
                MathTex(r"(Mg\sin\theta)\,x_2=\tfrac12Mv_B^2", font_size=32),
                MathTex(
                    r"v_B=\sqrt{2gx_2\sin\theta}=\sqrt{20}\approx4.47\ \text{m/s}",
                    font_size=32,
                    color=C_K,
                ),
            )
            .arrange(DOWN, buff=0.2)
            .move_to(sol)
        )
        self.play(FadeOut(sol))
        for m_ in solb:
            self.play(FadeIn(m_) if isinstance(m_, Text) else Write(m_), run_time=1.2)
        # بازپخش تا B
        self.play(s.animate.set_value(0), run_time=1)
        self.play(
            s.animate.set_value(x2), run_time=2.5, rate_func=rate_functions.ease_in_quad
        )
        self.play(Indicate(readout[1]), Indicate(solb[2]))
        self.wait(3)


# ================================================== ۱۰. جمع‌بندی
class Summary(Scene):
    def construct(self):
        self.add(title_bar("جمع‌بندی فصل ۵"))
        items = [
            ("کار نیروی ثابت", r"W=\vec F\cdot\Delta\vec r=F\,\Delta r\cos\theta"),
            ("مؤلفه‌ای", r"W=F_x\Delta x+F_y\Delta y+F_z\Delta z"),
            ("نیروی متغیر", r"W=\int_{r_1}^{r_2}\vec F\cdot d\vec r"),
            ("کار فنر", r"W=\tfrac12Kx^2"),
            ("بالا بردن آرام جسم", r"W=mgh"),
            ("انرژی جنبشی", r"K=\tfrac12mv^2"),
            ("قضیه کار-انرژی", r"W_{\rm net}=\Delta K"),
            ("یکا", r"1\,\text{J}=1\,\text{N}\cdot\text{m}=10^7\,\text{erg}"),
        ]
        rows = VGroup()
        for name, tex in items:
            rows.add(
                VGroup(MathTex(tex, font_size=36), fa(name, 26, C_WORK)).arrange(
                    RIGHT, buff=0.6
                )
            )
        rows.arrange(DOWN, buff=0.28).shift(DOWN * 0.4)
        xr = rows.get_right()[0]
        for r in rows:
            r[1].shift(RIGHT * (xr - r[1].get_right()[0]))
            r[0].next_to(r[1], LEFT, buff=0.6)
        for r in rows:
            self.play(FadeIn(r, shift=LEFT * 0.3), run_time=0.6)
        self.wait(4)
