"""
ارائهٔ «بردارها» با Manim  (برای تبدیل به ویدیو)

نصب:      pip install manim        (+ نصب LaTeX مثل MiKTeX / TeX Live و یک فونت فارسی)
رندر:     manim -pqh vectors_presentation.py Vectors        (کیفیت ۱۰۸۰p)
          manim -pqk vectors_presentation.py Vectors        (کیفیت 4K)
فونت:     متغیر FONT را با فونت فارسیِ نصب‌شده در سیستم خودتان عوض کنید
          (مثلاً "Vazirmatn" ، "Vazir" ، "B Nazanin" ، "Tahoma").

بردارهای اصلی (فقط ۳ بردار؛ کمتر از ۶ تا):
    A = (3, 2)     B = (1, 3)     D = (-2, 3)
بقیهٔ بردارها (مجموع‌ها و بردارهای یکه) نتیجهٔ محاسبه هستند.
دامنهٔ محورها در هر صحنه فقط ۱ واحد بزرگ‌تر از بزرگ‌ترین مولفه‌ها انتخاب می‌شود.
"""
from manim import *
import numpy as np

FONT = "Vazirmatn"

A_VEC = (3, 2)
B_VEC = (1, 3)
D_VEC = (-2, 3)

COL_A = BLUE
COL_B = ORANGE
COL_D = PURPLE_B
COL_S = YELLOW
COL_I = RED
COL_J = GREEN
COL_K = TEAL

PANEL = RIGHT * 3.7  # مرکز پنل فرمول‌ها (سمت راست)


# ---------------------------------------------------------------- ابزارها
def fa(text, size=30, color=WHITE):
    return Text(text, font=FONT, font_size=size, color=color)


def make_panel(*items, y=0.0, width=6.3, buff=0.35):
    g = VGroup(*items).arrange(DOWN, buff=buff)
    if g.width > width:
        g.scale_to_fit_width(width)
    g.move_to(PANEL + UP * y)
    return g


def arrow(ax, end, start=(0, 0), color=WHITE, width=5):
    return Arrow(ax.c2p(*start), ax.c2p(*end), buff=0, color=color,
                 stroke_width=width, max_tip_length_to_length_ratio=0.2,
                 max_stroke_width_to_length_ratio=10)


def tip_label(ax, end, tex, color, start=(0, 0), scale=0.9, buff=0.12):
    s = np.array(ax.c2p(*start))
    e = np.array(ax.c2p(*end))
    d = (e - s) / np.linalg.norm(e - s)
    lab = MathTex(tex, color=color).scale(scale)
    lab.next_to(e, d, buff=buff)
    return lab


def mid_label(ax, start, end, tex, color, side=1, scale=0.7, dist=0.4):
    s = np.array(ax.c2p(*start))
    e = np.array(ax.c2p(*end))
    d = (e - s) / np.linalg.norm(e - s)
    perp = np.array([-d[1], d[0], 0]) * side
    return MathTex(tex, color=color).scale(scale).move_to((s + e) / 2 + perp * dist)


class Vectors(Scene):
    # ------------------------------------------------------------ کمکی‌ها
    def axes(self, points, run_time=1.2):
        """محورها با دامنه‌ای فقط ۱ واحد بزرگ‌تر از مولفه‌ها."""
        xs = [p[0] for p in points] + [0]
        ys = [p[1] for p in points] + [0]
        x_min, x_max = int(np.floor(min(xs))) - 1, int(np.ceil(max(xs))) + 1
        y_min, y_max = int(np.floor(min(ys))) - 1, int(np.ceil(max(ys))) + 1
        unit = min(7.4 / (x_max - x_min), 5.0 / (y_max - y_min))
        ax = Axes(
            x_range=[x_min, x_max, 1], y_range=[y_min, y_max, 1],
            x_length=unit * (x_max - x_min), y_length=unit * (y_max - y_min),
            tips=True,
            axis_config={"tick_size": 0.05, "stroke_width": 2, "font_size": 20,
                         "color": GREY_B, "include_numbers": True},
            x_axis_config={"numbers_to_include": [i for i in range(x_min, x_max + 1) if i != 0]},
            y_axis_config={"numbers_to_include": [i for i in range(y_min, y_max + 1) if i != 0]},
        )
        ax.move_to(LEFT * 3.3 + DOWN * 0.6)
        labels = ax.get_axis_labels(MathTex("x"), MathTex("y"))
        self.play(Create(ax), Write(labels), run_time=run_time)
        ax.labels_group = labels
        return ax

    def show(self, group, wait=1.0):
        for m in group:
            self.play(Write(m) if isinstance(m, MathTex) else FadeIn(m), run_time=0.9)
            self.wait(wait)

    def clear_all(self):
        self.play(*[FadeOut(m) for m in self.mobjects])

    def make_title(self, text):
        t = fa(text, 40, YELLOW).to_edge(UP, buff=0.35)
        self.play(FadeIn(t, shift=DOWN * 0.3))
        return t

    # ------------------------------------------------------------ اجرا
    def construct(self):
        self.intro()
        self.sec_properties()
        self.sec_magnitude()
        self.sec_dot()
        self.sec_cross()
        self.sec_components()
        self.sec_unit()
        self.sec_formulas()
        self.outro()

    # ------------------------------------------------------------ مقدمه
    def intro(self):
        self.next_section("intro")
        t = fa("بردارها", 90, BLUE)
        s = fa("ویژگی‌ها، اندازه، ضرب داخلی و ضرب خارجی", 34)
        VGroup(t, s).arrange(DOWN, buff=0.5)
        self.play(Write(t))
        self.play(FadeIn(s, shift=UP * 0.3))
        self.wait(2)
        self.play(FadeOut(t), FadeOut(s))

        head = fa("سرفصل‌ها", 46, YELLOW).to_edge(UP, buff=0.6)
        items = [
            "۱  ویژگی‌های جمع بردارها (جابه‌جایی‌پذیری و شرکت‌پذیری)",
            "۲  اندازه و زاویهٔ بردار",
            "۳  ضرب داخلی",
            "۴  ضرب خارجی",
            "۵  مولفه‌ها و بردارهای یکه",
            "۶  فرمول اصلی بردار در دو بعد و سه بعد",
        ]
        g = VGroup(*[fa(i, 30) for i in items]).arrange(DOWN, aligned_edge=RIGHT, buff=0.4)
        g.next_to(head, DOWN, buff=0.7)
        self.play(FadeIn(head))
        for it in g:
            self.play(FadeIn(it, shift=LEFT * 0.3), run_time=0.7)
        self.wait(2)
        self.clear_all()

    # ------------------------------------------------------------ ۱) ویژگی‌ها
    def sec_properties(self):
        self.next_section("properties")
        title = self.make_title("ویژگی‌های جمع بردارها")

        # ---- جابه‌جایی‌پذیری
        A, B, S = A_VEC, B_VEC, (4, 5)
        ax = self.axes([A, B, S])
        a = arrow(ax, A, color=COL_A)
        b = arrow(ax, B, color=COL_B)
        la = tip_label(ax, A, r"\vec{A}", COL_A)
        lb = tip_label(ax, B, r"\vec{B}", COL_B)
        self.play(GrowArrow(a), GrowArrow(b), Write(la), Write(lb))

        head = fa("جابه‌جایی‌پذیری", 36, YELLOW)
        f1 = MathTex(r"\vec{A}+\vec{B}=\vec{B}+\vec{A}")
        f2 = MathTex(r"(3,2)+(1,3)=(4,5)")
        f3 = fa("ترتیب جمع، نتیجه را عوض نمی‌کند", 26)
        p = make_panel(head, f1, f2, f3, y=0.3)
        self.play(FadeIn(head))
        self.play(Write(f1))
        self.wait(0.5)

        # مسیر A سپس B
        b_moved = arrow(ax, S, start=A, color=COL_B)
        b_moved.set_opacity(0.7)
        s_vec = arrow(ax, S, color=COL_S, width=6)
        ls = tip_label(ax, S, r"\vec{A}+\vec{B}", COL_S)
        self.play(GrowArrow(b_moved))
        self.play(GrowArrow(s_vec), Write(ls))
        self.wait(1)
        # مسیر B سپس A
        a_moved = arrow(ax, S, start=B, color=COL_A)
        a_moved.set_opacity(0.7)
        self.play(FadeOut(b_moved))
        self.play(GrowArrow(a_moved))
        par = Polygon(ax.c2p(0, 0), ax.c2p(*A), ax.c2p(*S), ax.c2p(*B),
                      color=YELLOW, fill_opacity=0.15, stroke_width=0)
        self.play(FadeIn(par))
        self.play(Write(f2))
        self.play(FadeIn(f3))
        self.wait(2.5)
        self.play(*[FadeOut(m) for m in self.mobjects if m is not title])

        # ---- شرکت‌پذیری
        A, B, D, S = A_VEC, B_VEC, D_VEC, (2, 8)
        ax = self.axes([A, B, D, (4, 5), (-1, 6), S])
        head = fa("شرکت‌پذیری", 36, YELLOW)
        g1 = MathTex(r"(\vec{A}+\vec{B})+\vec{D}", color=WHITE)
        g2 = MathTex(r"\vec{A}+(\vec{B}+\vec{D})", color=WHITE)
        g3 = MathTex(r"=(2,8)", color=COL_S)
        f_eq = MathTex(r"(\vec{A}+\vec{B})+\vec{D}=\vec{A}+(\vec{B}+\vec{D})")
        note = fa("گروه‌بندی جمع، نتیجه را عوض نمی‌کند", 26)
        p = make_panel(head, g1, g2, f_eq, note, y=0.2)
        p.remove(g1, g2)  # فقط برای چیدمان استفاده شد
        head.move_to(PANEL + UP * 2.4)
        g1.move_to(PANEL + UP * 1.3)
        g2.move_to(PANEL + UP * 1.3)
        g3.next_to(g1, RIGHT)
        f_eq.move_to(PANEL + DOWN * 0.4)
        note.move_to(PANEL + DOWN * 1.2)
        self.play(FadeIn(head))

        # مسیر ۱
        a = arrow(ax, A, color=COL_A)
        b = arrow(ax, (4, 5), start=A, color=COL_B)
        grp = arrow(ax, (4, 5), color=GOLD, width=3)
        lg = mid_label(ax, (0, 0), (4, 5), r"\vec{A}+\vec{B}", GOLD)
        d = arrow(ax, S, start=(4, 5), color=COL_D)
        s_vec = arrow(ax, S, color=COL_S, width=6)
        ls = tip_label(ax, S, r"\vec{S}", COL_S)
        self.play(Write(g1))
        self.play(GrowArrow(a))
        self.play(GrowArrow(b))
        self.play(GrowArrow(grp), Write(lg))
        self.play(GrowArrow(d))
        self.play(GrowArrow(s_vec), Write(ls), Write(g3))
        self.wait(1.5)
        path1 = VGroup(a, b, grp, lg, d, s_vec, ls, g1, g3)
        self.play(FadeOut(path1))

        # مسیر ۲
        b = arrow(ax, B, color=COL_B)
        d = arrow(ax, (-1, 6), start=B, color=COL_D)
        grp = arrow(ax, (-1, 6), color=GOLD, width=3)
        lg = mid_label(ax, (0, 0), (-1, 6), r"\vec{B}+\vec{D}", GOLD)
        a = arrow(ax, S, start=(-1, 6), color=COL_A)
        s_vec = arrow(ax, S, color=COL_S, width=6)
        g3b = MathTex(r"=(2,8)", color=COL_S).next_to(g2, RIGHT)
        self.play(Write(g2))
        self.play(GrowArrow(b))
        self.play(GrowArrow(d))
        self.play(GrowArrow(grp), Write(lg))
        self.play(GrowArrow(a))
        self.play(GrowArrow(s_vec), Write(tip_label(ax, S, r"\vec{S}", COL_S)), Write(g3b))
        self.wait(1)
        self.play(Write(f_eq))
        self.play(FadeIn(note))
        self.wait(2.5)
        self.play(*[FadeOut(m) for m in self.mobjects if m is not title])

        # ---- خواص دیگر
        rows = [
            (r"k(\vec{A}+\vec{B})=k\vec{A}+k\vec{B}", "توزیع‌پذیری ضرب اسکالر"),
            (r"(ab)\vec{A}=a(b\vec{A})", "شرکت‌پذیری ضرب اسکالر"),
            (r"\vec{A}+\vec{0}=\vec{A}", "عضو خنثی جمع"),
            (r"\vec{A}+(-\vec{A})=\vec{0}", "قرینهٔ بردار"),
        ]
        head = fa("خواص دیگر", 36, YELLOW).next_to(title, DOWN, buff=0.6)
        self.play(FadeIn(head))
        rws = VGroup(*[VGroup(MathTex(f), fa(t, 28)).arrange(RIGHT, buff=1.2) for f, t in rows])
        rws.arrange(DOWN, buff=0.6).next_to(head, DOWN, buff=0.7)
        for r in rws:
            self.play(FadeIn(r, shift=UP * 0.2), run_time=0.8)
            self.wait(0.8)
        self.wait(2)
        self.clear_all()

    # ------------------------------------------------------------ ۲) اندازه و زاویه
    def sec_magnitude(self):
        self.next_section("magnitude")
        title = self.make_title("اندازه و زاویهٔ بردار")
        A = A_VEC
        ax = self.axes([A])
        a = arrow(ax, A, color=COL_A, width=6)
        la = tip_label(ax, A, r"\vec{A}", COL_A)
        self.play(GrowArrow(a), Write(la))

        o, foot, tip = ax.c2p(0, 0), ax.c2p(A[0], 0), ax.c2p(*A)
        hx = Line(o, foot, color=COL_I, stroke_width=6)
        vy = Line(foot, tip, color=COL_J, stroke_width=6)
        lx = MathTex("A_x", color=COL_I).next_to(hx, DOWN, buff=0.4)
        ly = MathTex("A_y", color=COL_J).next_to(vy, RIGHT, buff=0.15)
        self.play(Create(hx), Create(vy), Write(lx), Write(ly))

        ang = Angle(Line(o, ax.c2p(1, 0)), Line(o, tip), radius=0.7, color=YELLOW)
        half = np.arctan2(A[1], A[0]) / 2
        th = MathTex(r"\theta", color=YELLOW).move_to(o + 1.05 * np.array([np.cos(half), np.sin(half), 0]))
        self.play(Create(ang), Write(th))

        h1 = fa("اندازهٔ بردار", 30, COL_A)
        f1 = MathTex(r"|\vec{A}|=\sqrt{A_x^2+A_y^2}")
        f2 = MathTex(r"=\sqrt{3^2+2^2}=\sqrt{13}\approx 3.61")
        h2 = fa("زاویه با محور x", 30, YELLOW)
        f3 = MathTex(r"\theta=\tan^{-1}\!\left(\frac{A_y}{A_x}\right)", color=YELLOW)
        f4 = MathTex(r"=\tan^{-1}\!\left(\frac{2}{3}\right)\approx 33.7^\circ")
        note = fa("اگر مولفهٔ x منفی باشد، ۱۸۰ درجه به زاویه اضافه می‌شود", 22, GREY_B)
        p = make_panel(h1, f1, f2, h2, f3, f4, note, y=0.2, buff=0.3)
        self.show(p, wait=1.0)
        box = SurroundingRectangle(f3, color=YELLOW, buff=0.15)
        self.play(Create(box))
        self.wait(3)
        self.clear_all()

    # ------------------------------------------------------------ ۳) ضرب داخلی
    def sec_dot(self):
        self.next_section("dot")
        title = self.make_title("ضرب داخلی")
        d1 = fa("تعریف", 32, YELLOW)
        d2 = MathTex(r"\vec{A}\cdot\vec{B}=A_xB_x+A_yB_y")
        d3 = MathTex(r"\vec{A}\cdot\vec{B}=|\vec{A}|\,|\vec{B}|\cos\theta")
        d4 = fa("نتیجهٔ ضرب داخلی یک عدد (اسکالر) است", 28)
        g = VGroup(d1, d2, d3, d4).arrange(DOWN, buff=0.55).move_to(ORIGIN + DOWN * 0.3)
        self.show(g, wait=1.2)
        self.wait(2)
        self.play(FadeOut(g))

        # ---- مثال ۱
        A, B = A_VEC, B_VEC
        ax = self.axes([A, B])
        a = arrow(ax, A, color=COL_A)
        b = arrow(ax, B, color=COL_B)
        la = tip_label(ax, A, r"\vec{A}", COL_A)
        lb = tip_label(ax, B, r"\vec{B}", COL_B)
        self.play(GrowArrow(a), GrowArrow(b), Write(la), Write(lb))
        o = ax.c2p(0, 0)
        ang = Angle(Line(o, ax.c2p(*A)), Line(o, ax.c2p(*B)), radius=0.9, color=YELLOW)
        mid = (np.arctan2(A[1], A[0]) + np.arctan2(B[1], B[0])) / 2
        th = MathTex(r"\theta", color=YELLOW).move_to(o + 1.25 * np.array([np.cos(mid), np.sin(mid), 0]))
        self.play(Create(ang), Write(th))

        h = fa("مثال ۱", 34, YELLOW)
        e0 = MathTex(r"\vec{A}=(3,2),\quad \vec{B}=(1,3)")
        e1 = MathTex(r"\vec{A}\cdot\vec{B}=(3)(1)+(2)(3)")
        e2 = MathTex(r"=3+6=9", color=YELLOW)
        e3 = MathTex(r"\cos\theta=\frac{9}{\sqrt{13}\,\sqrt{10}}\approx 0.79")
        e4 = MathTex(r"\theta\approx 37.9^\circ")
        e5 = fa("حاصل مثبت است، پس زاویه حاده است", 24, GREY_B)
        p = make_panel(h, e0, e1, e2, e3, e4, e5, y=0.2, buff=0.28)
        self.show(p, wait=0.9)
        self.wait(2.5)
        self.play(*[FadeOut(m) for m in self.mobjects if m is not title])

        # ---- مثال ۲
        A, D = A_VEC, D_VEC
        ax = self.axes([A, D])
        a = arrow(ax, A, color=COL_A)
        d = arrow(ax, D, color=COL_D)
        la = tip_label(ax, A, r"\vec{A}", COL_A)
        ld = tip_label(ax, D, r"\vec{D}", COL_D)
        self.play(GrowArrow(a), GrowArrow(d), Write(la), Write(ld))
        o = ax.c2p(0, 0)
        ra = RightAngle(Line(o, ax.c2p(*A)), Line(o, ax.c2p(*D)), length=0.4, color=YELLOW)
        self.play(Create(ra))

        h = fa("مثال ۲", 34, YELLOW)
        e0 = MathTex(r"\vec{A}=(3,2),\quad \vec{D}=(-2,3)")
        e1 = MathTex(r"\vec{A}\cdot\vec{D}=(3)(-2)+(2)(3)")
        e2 = MathTex(r"=-6+6=0", color=YELLOW)
        e3 = fa("حاصل صفر است، پس دو بردار بر هم عمودند", 26, GREY_B)
        p = make_panel(h, e0, e1, e2, e3, y=0.2, buff=0.35)
        self.show(p, wait=0.9)
        self.wait(3)
        self.clear_all()

    # ------------------------------------------------------------ ۴) ضرب خارجی
    def sec_cross(self):
        self.next_section("cross")
        title = self.make_title("ضرب خارجی")
        d1 = fa("تعریف", 32, YELLOW)
        d2 = MathTex(r"\vec{A}\times\vec{B}=|\vec{A}|\,|\vec{B}|\sin\theta\;\hat{n}")
        d3 = MathTex(r"\vec{A}\times\vec{B}=\begin{vmatrix}\hat{\imath}&\hat{\jmath}&\hat{k}\\A_x&A_y&A_z\\B_x&B_y&B_z\end{vmatrix}").scale(0.9)
        d4 = fa("نتیجه یک بردار است و بر هر دو بردار عمود است (قاعدهٔ دست راست)", 26)
        d5 = fa("اندازهٔ آن برابر مساحت متوازی‌الاضلاع ساخته‌شده با دو بردار است", 26)
        g = VGroup(d1, d2, d3, d4, d5).arrange(DOWN, buff=0.45).move_to(DOWN * 0.4)
        self.show(g, wait=1.2)
        self.wait(2)
        self.play(FadeOut(g))

        def example(P, Q, namep, nameq, colp, colq, summ, res, res_tex, extra, head_txt):
            ax = self.axes([P, Q, summ])
            a = arrow(ax, P, color=colp)
            b = arrow(ax, Q, color=colq)
            la = tip_label(ax, P, rf"\vec{{{namep}}}", colp)
            lb = tip_label(ax, Q, rf"\vec{{{nameq}}}", colq)
            self.play(GrowArrow(a), GrowArrow(b), Write(la), Write(lb))
            par = Polygon(ax.c2p(0, 0), ax.c2p(*P), ax.c2p(*summ), ax.c2p(*Q),
                          color=YELLOW, fill_opacity=0.25, stroke_width=2)
            sym = VGroup(Circle(radius=0.2, color=YELLOW), Dot(radius=0.05, color=YELLOW))
            sym.move_to(par.get_center())
            self.play(FadeIn(par), Create(sym))

            h = fa(head_txt, 34, YELLOW)
            e0 = MathTex(rf"\vec{{{namep}}}=({P[0]},{P[1]},0),\quad \vec{{{nameq}}}=({Q[0]},{Q[1]},0)")
            e1 = MathTex(rf"\vec{{{namep}}}\times\vec{{{nameq}}}=({namep}_x{nameq}_y-{namep}_y{nameq}_x)\,\hat{{k}}")
            e2 = MathTex(rf"=({P[0]}\cdot{Q[1]}-({P[1]})({Q[0]}))\,\hat{{k}}")
            e3 = MathTex(res_tex, color=YELLOW)
            e4 = fa(f"مساحت متوازی‌الاضلاع = {res}", 26)
            e5 = fa("نماد ⊙ یعنی جهت k به سمت بیننده است", 22, GREY_B)
            items = [h, e0, e1, e2, e3, e4, e5]
            if extra:
                items.insert(6, MathTex(extra))
            p = make_panel(*items, y=0.1, buff=0.25)
            self.show(p, wait=0.8)
            self.wait(2.5)

        example(A_VEC, B_VEC, "A", "B", COL_A, COL_B, (4, 5), 7,
                r"=7\,\hat{k}", r"\vec{B}\times\vec{A}=-7\,\hat{k}", "مثال ۱")
        self.play(*[FadeOut(m) for m in self.mobjects if m is not title])
        example(A_VEC, D_VEC, "A", "D", COL_A, COL_D, (1, 5), 13,
                r"=13\,\hat{k}", None, "مثال ۲")
        self.wait(1)
        self.clear_all()

    # ------------------------------------------------------------ ۵) مولفه‌ها
    def sec_components(self):
        self.next_section("components")
        title = self.make_title("مولفه‌های x و y بردارها")
        ax = self.axes([A_VEC, B_VEC, D_VEC])

        h = fa("مولفه‌ها", 34, YELLOW)
        t1 = fa("مولفهٔ x یعنی تصویر بردار روی محور x", 24)
        t2 = fa("مولفهٔ y یعنی تصویر بردار روی محور y", 24)
        static = make_panel(h, t1, t2, y=2.0, buff=0.3)
        self.play(FadeIn(static))

        for name, v, col in [("A", A_VEC, COL_A), ("B", B_VEC, COL_B), ("D", D_VEC, COL_D)]:
            arr = arrow(ax, v, color=col, width=6)
            lab = tip_label(ax, v, rf"\vec{{{name}}}", col)
            o, foot, tip, yp = ax.c2p(0, 0), ax.c2p(v[0], 0), ax.c2p(*v), ax.c2p(0, v[1])
            d1 = DashedLine(tip, foot, color=col, stroke_width=2)
            d2 = DashedLine(tip, yp, color=col, stroke_width=2)
            sx = Line(o, foot, color=col, stroke_width=7)
            sy = Line(o, yp, color=col, stroke_width=7)
            bx = Brace(Line(o, foot), direction=DOWN, buff=0.45, color=col)
            tx = bx.get_tex(f"{name}_x={v[0]}").set_color(col)
            if v[0] > 0:
                by = Brace(Line(o, yp), direction=LEFT, buff=0.55, color=col)
            else:
                by = Brace(Line(o, yp), direction=RIGHT, buff=0.12, color=col)
            ty = by.get_tex(f"{name}_y={v[1]}").set_color(col)
            f = MathTex(rf"\vec{{{name}}}=({name}_x,{name}_y)=({v[0]},{v[1]})", color=col)
            f.move_to(PANEL + DOWN * 0.6)

            self.play(GrowArrow(arr), Write(lab))
            self.play(Create(d1), Create(d2))
            self.play(Create(sx), GrowFromCenter(bx), Write(tx))
            self.play(Create(sy), GrowFromCenter(by), Write(ty))
            self.play(Write(f))
            self.wait(2)
            self.play(*[FadeOut(m) for m in (arr, lab, d1, d2, sx, sy, bx, tx, by, ty, f)])
        self.wait(0.5)
        self.clear_all()

    # ------------------------------------------------------------ بردارهای یکه
    def sec_unit(self):
        self.next_section("unit")
        title = self.make_title("بردارهای یکه")
        A = A_VEC
        ax = self.axes([A])
        i_vec = arrow(ax, (1, 0), color=COL_I, width=6)
        j_vec = arrow(ax, (0, 1), color=COL_J, width=6)
        li = MathTex(r"\hat{\imath}", color=COL_I).scale(0.9).next_to(ax.c2p(1, 0), DOWN, buff=0.3)
        lj = MathTex(r"\hat{\jmath}", color=COL_J).scale(0.9).next_to(ax.c2p(0, 1), LEFT, buff=0.3)

        h = fa("بردار یکه، برداری با اندازهٔ ۱ است", 28, YELLOW)
        t = fa("فقط جهت را نشان می‌دهد", 26)
        u1 = MathTex(r"\hat{\imath}=(1,0)", color=COL_I)
        u2 = MathTex(r"\hat{\jmath}=(0,1)", color=COL_J)
        u3 = MathTex(r"\hat{k}=(0,0,1)", color=COL_K)
        u4 = MathTex(r"|\hat{\imath}|=|\hat{\jmath}|=|\hat{k}|=1")
        p = make_panel(h, t, u1, u2, u3, u4, y=0.3, buff=0.3)
        self.play(FadeIn(h), FadeIn(t))
        self.play(GrowArrow(i_vec), Write(li), Write(u1))
        self.play(GrowArrow(j_vec), Write(lj), Write(u2))
        self.play(Write(u3))
        self.play(Write(u4))
        self.wait(2.5)
        self.play(FadeOut(p))

        # بردار یکهٔ A
        a = arrow(ax, A, color=COL_A, width=5)
        la = tip_label(ax, A, r"\vec{A}", COL_A)
        n = np.sqrt(13)
        u = (A[0] / n, A[1] / n)
        a_hat = arrow(ax, u, color=COL_S, width=6)
        lah = MathTex(r"\hat{A}", color=COL_S).scale(0.9).next_to(ax.c2p(*u), UP, buff=0.12)
        self.play(GrowArrow(a), Write(la))
        self.play(GrowArrow(a_hat), Write(lah))

        h2 = fa("بردار یکهٔ هم‌جهت با A", 30, YELLOW)
        g1 = MathTex(r"\hat{A}=\frac{\vec{A}}{|\vec{A}|}", color=COL_S)
        g2 = MathTex(r"=\left(\frac{3}{\sqrt{13}},\frac{2}{\sqrt{13}}\right)")
        g3 = MathTex(r"\approx(0.83,\,0.55)")
        g4 = MathTex(r"|\hat{A}|=1")
        q = make_panel(h2, g1, g2, g3, g4, y=0.3, buff=0.3)
        self.show(q, wait=1.0)
        self.wait(3)
        self.clear_all()

    # ------------------------------------------------------------ ۶) فرمول اصلی
    def sec_formulas(self):
        self.next_section("formulas")
        title = self.make_title("فرمول اصلی بردار با بردارهای یکه")

        # ---- دو بعد
        A = A_VEC
        ax = self.axes([A])
        a = arrow(ax, A, color=COL_A, width=5)
        la = tip_label(ax, A, r"\vec{A}", COL_A)
        ai = arrow(ax, (3, 0), color=COL_I, width=6)
        aj = arrow(ax, (3, 2), start=(3, 0), color=COL_J, width=6)
        lai = MathTex(r"3\hat{\imath}", color=COL_I).scale(0.9).next_to(ax.c2p(1.5, 0), DOWN, buff=0.4)
        laj = MathTex(r"2\hat{\jmath}", color=COL_J).scale(0.9).next_to(ax.c2p(3, 1), RIGHT, buff=0.15)
        self.play(GrowArrow(a), Write(la))
        self.play(GrowArrow(ai), Write(lai))
        self.play(GrowArrow(aj), Write(laj))

        h = fa("در دو بعد", 34, YELLOW)
        f1 = MathTex(r"\vec{A}=A_x\,\hat{\imath}+A_y\,\hat{\jmath}", color=YELLOW)
        f2 = MathTex(r"\vec{A}=3\,\hat{\imath}+2\,\hat{\jmath}")
        f3 = MathTex(r"|\vec{A}|=\sqrt{A_x^2+A_y^2}")
        f4 = MathTex(r"\vec{A}=|\vec{A}|\,\hat{A}")
        p = make_panel(h, f1, f2, f3, f4, y=0.2, buff=0.35)
        self.show(p, wait=1.0)
        self.wait(3)
        self.clear_all()

        # ---- سه بعد
        title = self.make_title("فرمول اصلی بردار با بردارهای یکه")
        c = LEFT * 3.3 + DOWN * 0.3
        ex = Arrow(c, c + RIGHT * 2.8, buff=0, color=COL_I, stroke_width=6)
        ey = Arrow(c, c + UP * 2.8, buff=0, color=COL_J, stroke_width=6)
        ez = Arrow(c, c + np.array([-1.5, -1.3, 0]), buff=0, color=COL_K, stroke_width=6)
        li = MathTex(r"\hat{\imath}", color=COL_I).next_to(ex, RIGHT, buff=0.1)
        lj = MathTex(r"\hat{\jmath}", color=COL_J).next_to(ey, UP, buff=0.1)
        lk = MathTex(r"\hat{k}", color=COL_K).next_to(ez, DOWN, buff=0.1)
        lx = MathTex("x", color=GREY_B).scale(0.7).next_to(ex, DOWN, buff=0.1)
        ly = MathTex("y", color=GREY_B).scale(0.7).next_to(ey, LEFT, buff=0.1)
        lz = MathTex("z", color=GREY_B).scale(0.7).next_to(ez, LEFT, buff=0.1)
        self.play(GrowArrow(ex), GrowArrow(ey), GrowArrow(ez))
        self.play(Write(li), Write(lj), Write(lk), FadeIn(lx), FadeIn(ly), FadeIn(lz))

        h = fa("در سه بعد", 34, YELLOW)
        f1 = MathTex(r"\vec{A}=A_x\,\hat{\imath}+A_y\,\hat{\jmath}+A_z\,\hat{k}", color=YELLOW)
        f2 = MathTex(r"|\vec{A}|=\sqrt{A_x^2+A_y^2+A_z^2}")
        f3 = MathTex(r"\hat{A}=\frac{\vec{A}}{|\vec{A}|}")
        f4 = MathTex(r"\vec{A}=(3,2,0)=3\,\hat{\imath}+2\,\hat{\jmath}+0\,\hat{k}")
        p = make_panel(h, f1, f2, f3, f4, y=0.2, buff=0.4)
        self.show(p, wait=1.0)
        self.wait(3)
        self.clear_all()

    # ------------------------------------------------------------ پایان
    def outro(self):
        self.next_section("outro")
        t = fa("پایان", 70, BLUE)
        s = fa("ممنون از توجه شما", 34)
        VGroup(t, s).arrange(DOWN, buff=0.5)
        self.play(Write(t))
        self.play(FadeIn(s))
        self.wait(2)
        self.play(FadeOut(t), FadeOut(s))

