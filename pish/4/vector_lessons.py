"""
ویدیوی آموزشی بردارها - Manim Community Edition (v0.18+)

اجرا (هر صحنه جداگانه):
manim -pqh vector_lessons.py S1_Decomposition
manim -pqh vector_lessons.py S2_Magnitude
manim -pqh vector_lessons.py S3_Operations
manim -pqh vector_lessons.py S4_TripleProduct
manim -pqh vector_lessons.py S5_CubeDiagonals

کیفیت بالا:  -pqh  یا  -pqk (4K)

نیازمندی‌ها:
  * LaTeX (برای MathTex)
  * یک فونت فارسی نصب‌شده؛ نامش را در FONT بنویسید (Vazirmatn, Sahel, Tahoma, ...).
  * Text در Manim از Pango استفاده می‌کند و شکل‌دهی/راست‌به‌چپ فارسی را خودش انجام می‌دهد.

هر صحنه یک «زیرنویس توضیحی» پایین صفحه دارد که با say("...") عوض می‌شود.
متن‌های توضیحی را راحت می‌توانید ویرایش کنید.
"""

from manim import *
import numpy as np

FONT = "Vazirmatn"  # <-- نام فونت فارسی نصب‌شده روی سیستم شما
BG = "#0f1b2d"

C_AX = RED
C_AY = GREEN
C_AZ = BLUE
C_A = "#e056fd"  # بنفش مثل اسلاید
C_NOTE = YELLOW
C_OK = "#92d050"  # سبز جواب‌ها

I_ = r"\hat{\imath}"
J_ = r"\hat{\jmath}"
K_ = r"\hat{k}"


def fa(s, size=34, color=WHITE, max_w=12.5):
    """متن فارسی؛ اگر خیلی پهن شد کوچک می‌شود."""
    t = Text(s, font=FONT, font_size=size, color=color)
    if t.width > max_w:
        t.scale_to_fit_width(max_w)
    return t


def fa_title(s, size=36):
    t = fa(s, size, YELLOW)
    ul = Underline(t, color=YELLOW)
    return VGroup(t, ul)


def boxed(tex, color=C_OK, scale=1.0):
    """فرمول نتیجه داخل کادر رنگی"""
    m = MathTex(tex, color=BLACK).scale(scale)
    b = SurroundingRectangle(
        m, color=color, fill_color=color, fill_opacity=1, buff=0.18
    )
    return VGroup(b, m)


def angle_arc(origin, u, v, r=0.8, color=WHITE):
    """کمان زاویه بین دو جهت u و v در فضای سه‌بعدی + نقطه‌ی مناسب برای برچسب"""
    u = np.array(u, dtype=float)
    v = np.array(v, dtype=float)
    u /= np.linalg.norm(u)
    v /= np.linalg.norm(v)
    ang = float(np.arccos(np.clip(np.dot(u, v), -1, 1)))
    w = v - np.dot(v, u) * u
    w /= np.linalg.norm(w)
    origin = np.array(origin, dtype=float)
    arc = ParametricFunction(
        lambda t: origin + r * (np.cos(t) * u + np.sin(t) * w),
        t_range=[0, ang],
        color=color,
        stroke_width=5,
    )
    mid = origin + (r + 0.35) * (np.cos(ang / 2) * u + np.sin(ang / 2) * w)
    return arc, mid


# ----------------------------------------------------------------------
# کلاس‌های پایه با زیرنویس توضیحی
# ----------------------------------------------------------------------
class Narrated2D(Scene):
    cap = None

    def say(self, text, color=WHITE, size=28):
        new = fa(text, size, color).to_edge(DOWN, buff=0.35)
        if self.cap is None:
            self.play(FadeIn(new, shift=UP * 0.15), run_time=0.5)
        else:
            self.play(FadeOut(self.cap), FadeIn(new, shift=UP * 0.15), run_time=0.5)
        self.cap = new


class Narrated3D(ThreeDScene):
    cap = None

    def show_fixed(self, m, anim=Write, **kw):
        self.add_fixed_in_frame_mobjects(m)
        self.remove(m)
        self.play(anim(m), **kw)

    def say(self, text, color=WHITE, size=28):
        new = fa(text, size, color).to_edge(DOWN, buff=0.35)
        self.add_fixed_in_frame_mobjects(new)
        self.remove(new)
        if self.cap is None:
            self.play(FadeIn(new, shift=UP * 0.15), run_time=0.5)
        else:
            self.play(FadeOut(self.cap), FadeIn(new, shift=UP * 0.15), run_time=0.5)
        self.cap = new

    def make_axes(self, shift=RIGHT * 1.6):
        axes = ThreeDAxes(
            x_range=[0, 4, 1],
            y_range=[0, 4, 1],
            z_range=[0, 4, 1],
            x_length=4,
            y_length=4,
            z_length=4,
            axis_config={"color": GREY_B},
        ).shift(shift)
        c = axes.c2p
        for txt, pos in (("x", c(4.4, 0, 0)), ("y", c(0, 4.4, 0)), ("z", c(0, 0, 4.4))):
            lab = MathTex(txt).scale(0.8).move_to(pos)
            self.add_fixed_orientation_mobjects(lab)
        return axes


# ======================================================================
# اسلاید ۱: تجزیه‌ی بردار a در دستگاه مختصات دکارتی سه‌بعدی
# ======================================================================
class S1_Decomposition(Narrated3D):
    def construct(self):
        self.camera.background_color = BG
        self.set_camera_orientation(phi=70 * DEGREES, theta=-60 * DEGREES)

        title = fa_title("تجزیه‌ی بردار a در دستگاه مختصات دکارتی سه‌بعدی", 30)
        title.to_corner(UR, buff=0.3)
        self.show_fixed(title)

        axes = self.make_axes()
        c = axes.c2p
        O = c(0, 0, 0)
        ax_, ay_, az_ = 2, 3, 2.5
        P = c(ax_, ay_, az_)
        Q = c(ax_, ay_, 0)

        self.say("یک دستگاه مختصات سه‌بعدی با محورهای x و y و z داریم")
        self.play(Create(axes), run_time=1.5)

        # بردار a
        self.say("یک بردار دلخواه a را از مبدأ O تا نقطه‌ی P در نظر می‌گیریم")
        vec_a = Arrow3D(O, P, color=C_A)
        lab_a = MathTex(r"\vec a", color=C_A).scale(0.9).move_to(c(1.0, 1.7, 1.8))
        self.add_fixed_orientation_mobjects(lab_a)
        self.play(Create(vec_a), FadeIn(lab_a))
        self.wait(0.5)

        # تصویرها
        self.say("از نوک بردار عمودهایی بر محورها و صفحه‌ها فرود می‌آوریم (خط‌چین‌ها)")
        d1 = DashedLine(P, Q, color=WHITE)
        d2 = DashedLine(Q, c(ax_, 0, 0), color=WHITE)
        d3 = DashedLine(Q, c(0, ay_, 0), color=WHITE)
        d4 = DashedLine(P, c(0, 0, az_), color=WHITE)
        oq_line = DashedLine(O, Q, color=GREY_A)
        self.play(Create(d1), Create(oq_line))
        self.play(Create(d2), Create(d3), Create(d4))

        # مؤلفه‌ها
        self.say("سه مؤلفه‌ی بردار: aₓ روی محور x، a_y روی محور y و a_z روی محور z")
        vx = Arrow3D(O, c(ax_, 0, 0), color=C_AX)
        vy = Arrow3D(O, c(0, ay_, 0), color=C_AY)
        vz = Arrow3D(O, c(0, 0, az_), color=C_AZ)
        lx = MathTex("a_x", color=C_AX).scale(0.8).move_to(c(ax_ + 0.4, -0.3, 0))
        ly = MathTex("a_y", color=C_AY).scale(0.8).move_to(c(-0.3, ay_ + 0.4, 0))
        lz = MathTex("a_z", color=C_AZ).scale(0.8).move_to(c(0, -0.4, az_))
        for l in (lx, ly, lz):
            self.add_fixed_orientation_mobjects(l)
        self.play(
            Create(vx), Create(vy), Create(vz), FadeIn(lx), FadeIn(ly), FadeIn(lz)
        )
        self.wait(0.5)

        # پنل فرمول‌ها
        f1 = MathTex(r"\vec{OQ}=a_x" + I_ + r"+a_y" + J_)
        f2 = MathTex(r"\vec a=\vec{OP}=\vec{OQ}+\vec{OR}")
        f3 = MathTex(r"=a_x" + I_ + r"+a_y" + J_ + r"+a_z" + K_)
        f_final = MathTex(
            r"\vec a=a_x" + I_ + r"+a_y" + J_ + r"+a_z" + K_, color=YELLOW
        )
        panel = (
            VGroup(f1, f2, f3).arrange(DOWN, aligned_edge=LEFT, buff=0.25).scale(0.7)
        )
        panel.to_corner(UL, buff=0.4).shift(DOWN * 0.3)
        f3.shift(RIGHT * 0.4)
        f_final.scale(0.8).next_to(panel, DOWN, buff=0.35, aligned_edge=LEFT)
        box = SurroundingRectangle(f_final, color=YELLOW, buff=0.12)

        self.say("OQ تصویر بردار روی صفحه‌ی xy است و برابر است با aₓ i + a_y j")
        self.show_fixed(f1)
        self.wait(0.5)
        self.say("بردار a برابر است با جمع OQ و OR (که OR همان مؤلفه‌ی a_z است)")
        self.show_fixed(f2)
        self.show_fixed(f3)
        self.wait(0.5)
        self.say("پس بردار a را بر حسب بردارهای یکه‌ی i و j و k می‌نویسیم", C_NOTE)
        self.show_fixed(f_final)
        self.add_fixed_in_frame_mobjects(box)
        self.remove(box)
        self.play(Create(box))
        self.wait(1)

        # زاویه‌ها
        self.say("α و β و γ زاویه‌های بردار a با محورهای x و y و z هستند")
        u_x = np.array(c(1, 0, 0)) - np.array(O)
        u_y = np.array(c(0, 1, 0)) - np.array(O)
        u_z = np.array(c(0, 0, 1)) - np.array(O)
        v_a = np.array(P) - np.array(O)
        arcs = []
        for u, sym, col, r in (
            (u_x, r"\alpha", C_AX, 0.9),
            (u_y, r"\beta", C_AY, 1.1),
            (u_z, r"\gamma", C_AZ, 1.0),
        ):
            arc, mid = angle_arc(O, u, v_a, r=r, color=col)
            lab = MathTex(sym, color=col).scale(0.8).move_to(mid)
            self.add_fixed_orientation_mobjects(lab)
            arcs.append((arc, lab))
        self.play(
            *[Create(a) for a, _ in arcs], *[FadeIn(l) for _, l in arcs], run_time=2
        )
        self.wait(1)

        # کسینوس‌های هادی
        self.say(
            "مؤلفه‌ها برابرند با اندازه‌ی بردار ضرب‌در کسینوس زاویه‌اش؛ این‌ها کسینوس‌های هادی‌اند",
            C_NOTE,
        )
        cos_f = (
            VGroup(
                MathTex(r"a_x=a\cos\alpha", color=C_AX),
                MathTex(r"a_y=a\cos\beta", color=C_AY),
                MathTex(r"a_z=a\cos\gamma", color=C_AZ),
            )
            .arrange(DOWN, aligned_edge=LEFT, buff=0.2)
            .scale(0.7)
        )
        cos_txt = fa("کسینوس‌های هادی", 24, C_NOTE)
        cos_group = VGroup(cos_txt, cos_f).arrange(DOWN, buff=0.2)
        cos_group.to_edge(LEFT, buff=0.5).shift(DOWN * 1.9)
        self.show_fixed(cos_group)

        self.begin_ambient_camera_rotation(rate=0.15)
        self.wait(5)
        self.stop_ambient_camera_rotation()
        self.wait(1)


# ======================================================================
# اسلاید ۲: اندازه‌ی بردار a
# ======================================================================
class S2_Magnitude(Narrated3D):
    def construct(self):
        self.camera.background_color = BG
        self.set_camera_orientation(phi=70 * DEGREES, theta=-60 * DEGREES)

        title = fa_title("اندازه‌ی بردار a", 34)
        title.to_corner(UR, buff=0.3)
        self.show_fixed(title)

        axes = self.make_axes()
        c = axes.c2p
        O = c(0, 0, 0)
        ax_, ay_, az_ = 2, 3, 2.5
        A = c(ax_, 0, 0)
        B = c(ax_, ay_, 0)
        P = c(ax_, ay_, az_)

        self.say("می‌خواهیم اندازه‌ی بردار a را از روی مؤلفه‌هایش پیدا کنیم")
        self.play(Create(axes))
        vec_a = Arrow3D(O, P, color=C_A)
        la = MathTex(r"\vec a", color=C_A).scale(0.9).move_to(c(0.9, 1.6, 1.8))
        self.add_fixed_orientation_mobjects(la)
        self.play(Create(vec_a), FadeIn(la))

        # مرحله ۱
        self.say("ابتدا در صفحه‌ی xy: ضلع‌های aₓ و a_y با هم زاویه‌ی ۹۰ درجه دارند")
        seg_x = Line(O, A, color=C_AX, stroke_width=6)
        seg_y = Line(A, B, color=C_AY, stroke_width=6)
        lx = MathTex("a_x", color=C_AX).scale(0.7).move_to(c(ax_ / 2, -0.4, 0))
        ly = MathTex("a_y", color=C_AY).scale(0.7).move_to(c(ax_ + 0.5, ay_ / 2, 0))
        for l in (lx, ly):
            self.add_fixed_orientation_mobjects(l)
        self.play(Create(seg_x), FadeIn(lx))
        self.play(Create(seg_y), FadeIn(ly))

        self.say("طبق قضیه‌ی فیثاغورس، وتر این مثلث برابر √(aₓ² + a_y²) است")
        diag = Line(O, B, color=ORANGE, stroke_width=6)
        ldiag = (
            MathTex(r"\sqrt{a_x^2+a_y^2}", color=ORANGE)
            .scale(0.7)
            .move_to(c(0.5, 2.0, 0))
        )
        self.add_fixed_orientation_mobjects(ldiag)
        self.play(Create(diag), FadeIn(ldiag))
        self.wait(0.5)

        # مرحله ۲
        self.say("حالا مثلث قائم‌الزاویه‌ی دوم: یک ضلع این وتر و ضلع دیگر a_z است")
        seg_z = Line(B, P, color=C_AZ, stroke_width=6)
        lz = MathTex("a_z", color=C_AZ).scale(0.7).move_to(c(ax_ + 0.5, ay_, az_ / 2))
        self.add_fixed_orientation_mobjects(lz)
        self.play(Create(seg_z), FadeIn(lz))
        self.say("وتر این مثلث همان بردار a است؛ دوباره فیثاغورس را به‌کار می‌بریم")
        self.play(Indicate(vec_a, color=YELLOW))

        s1 = MathTex(r"a=\sqrt{\left(\sqrt{a_x^2+a_y^2}\right)^2+a_z^2}").scale(0.75)
        s1.to_corner(UL, buff=0.4).shift(DOWN * 0.3)
        self.show_fixed(s1)
        self.wait(0.5)

        self.say("رادیکال و توان ۲ یکدیگر را خنثی می‌کنند", C_NOTE)
        res = boxed(r"a=\sqrt{a_x^2+a_y^2+a_z^2}", "#d6edb0", 0.85)
        res.next_to(s1, DOWN, buff=0.5, aligned_edge=LEFT)
        s1_copy = s1.copy()
        self.add_fixed_in_frame_mobjects(res, s1_copy)
        self.remove(res, s1_copy)
        self.add(s1_copy)
        self.play(ReplacementTransform(s1_copy, res))
        self.wait(1)

        # نتیجه‌ی جانبی: رابطه‌ی کسینوس‌های هادی
        self.say(
            "اگر aₓ=a cosα و a_y=a cosβ و a_z=a cosγ را جایگذاری و بر a² تقسیم کنیم:",
            C_NOTE,
        )
        cosid = MathTex(r"\cos^2\alpha+\cos^2\beta+\cos^2\gamma=1", color=YELLOW).scale(
            0.75
        )
        cosid.next_to(res, DOWN, buff=0.5, aligned_edge=LEFT)
        self.show_fixed(cosid)

        self.begin_ambient_camera_rotation(rate=0.15)
        self.wait(4)
        self.stop_ambient_camera_rotation()
        self.wait(1)


# ======================================================================
# اسلاید ۳: مثال جمع و ضرب اسکالر بردارها
# ======================================================================
class S3_Operations(Narrated2D):
    def construct(self):
        self.camera.background_color = BG

        q = fa("سوال: حاصل a+2b و 3b−2a و (1/2)a+b را برای جفت بردار زیر بیابید.", 30)
        q.to_edge(UP, buff=0.4)
        self.play(Write(q))

        given = (
            VGroup(
                MathTex(r"\vec a=2" + I_ + r"+4" + J_ + r"+6" + K_),
                MathTex(r"\vec b=-" + I_ + r"+" + J_ + r"-3" + K_),
            )
            .arrange(RIGHT, buff=1.2)
            .scale(0.85)
        )
        given.next_to(q, DOWN, buff=0.4)
        self.play(Write(given))
        self.say("برای هر عبارت، اول ضرب عدد در بردار و بعد جمع مؤلفه‌های هم‌نام")

        def column(title_tex, scal_lines, sum_tex, res_tex):
            title = MathTex(title_tex, color=C_A).scale(0.85)
            scal = VGroup(*[MathTex(l).scale(0.7) for l in scal_lines])
            scal.arrange(DOWN, aligned_edge=LEFT, buff=0.2)
            sumline = MathTex(sum_tex, color=YELLOW).scale(0.7)
            res = boxed(res_tex, C_OK, 0.75)
            col = VGroup(title, scal, sumline, res).arrange(DOWN, buff=0.35)
            return col, title, scal, sumline, res

        cols = [
            column(
                r"\vec a+2\vec b",
                [
                    r"\vec a=2" + I_ + r"+4" + J_ + r"+6" + K_,
                    r"2\vec b=-2" + I_ + r"+2" + J_ + r"-6" + K_,
                ],
                r"=(2-2)" + I_ + r"+(4+2)" + J_ + r"+(6-6)" + K_,
                r"\vec a+2\vec b=6" + J_,
            ),
            column(
                r"3\vec b-2\vec a",
                [
                    r"-2\vec a=-4" + I_ + r"-8" + J_ + r"-12" + K_,
                    r"3\vec b=-3" + I_ + r"+3" + J_ + r"-9" + K_,
                ],
                r"=(-4-3)" + I_ + r"+(-8+3)" + J_ + r"+(-12-9)" + K_,
                r"3\vec b-2\vec a=-7" + I_ + r"-5" + J_ + r"-21" + K_,
            ),
            column(
                r"\tfrac12\vec a+\vec b",
                [
                    r"\tfrac12\vec a=" + I_ + r"+2" + J_ + r"+3" + K_,
                    r"\vec b=-" + I_ + r"+" + J_ + r"-3" + K_,
                ],
                r"=(1-1)" + I_ + r"+(2+1)" + J_ + r"+(3-3)" + K_,
                r"\tfrac12\vec a+\vec b=3" + J_,
            ),
        ]
        allcols = VGroup(*[cl[0] for cl in cols]).arrange(
            RIGHT, buff=0.5, aligned_edge=UP
        )
        if allcols.width > 13.4:
            allcols.scale_to_fit_width(13.4)
        allcols.next_to(given, DOWN, buff=0.45)

        results_caps = [
            "مؤلفه‌های i و k صفر شدند؛ فقط 6j می‌ماند",
            "این بار هیچ مؤلفه‌ای صفر نشد",
            "دوباره مؤلفه‌های i و k صفر شدند؛ جواب 3j است",
        ]
        for n, (col, title, scal, sumline, res) in enumerate(cols):
            self.play(Write(title))
            if n == 0:
                self.say("ضرب عدد در بردار: هر مؤلفه در آن عدد ضرب می‌شود")
            for line in scal:
                self.play(Write(line))
            if n == 0:
                self.say("جمع بردارها: i با i، j با j و k با k جمع می‌شود", C_NOTE)
            self.play(Write(sumline))
            self.play(FadeIn(res, shift=UP * 0.2))
            self.say(results_caps[n])
            self.wait(0.8)

        self.wait(2)


# ======================================================================
# اسلاید ۴: حاصل‌ضرب مخلوط  a · (b × c)
# ======================================================================
class S4_TripleProduct(Narrated2D):
    def construct(self):
        self.camera.background_color = BG

        head = fa("مثال: سه بردار a و b و c مفروض‌اند. حاصل‌ضرب a·(b×c) را بیابید.", 30)
        head.to_edge(UP, buff=0.4)
        self.play(Write(head))

        vecs = (
            VGroup(
                MathTex(r"\vec a=3" + I_ + r"+3" + J_ + r"-2" + K_, color=C_A),
                MathTex(r"\vec b=-" + I_ + r"-4" + J_ + r"+2" + K_, color=C_AY),
                MathTex(r"\vec c=2" + I_ + r"+2" + J_ + r"+" + K_, color=C_AZ),
            )
            .arrange(RIGHT, buff=0.8)
            .scale(0.8)
        )
        vecs.next_to(head, DOWN, buff=0.4)
        self.play(Write(vecs))

        self.say("اول باید ضرب خارجی b × c را حساب کنیم؛ نتیجه‌اش یک بردار است", C_NOTE)
        formula = MathTex(
            r"\vec b\times\vec c=(b_yc_z-b_zc_y)"
            + I_
            + r"+(b_zc_x-b_xc_z)"
            + J_
            + r"+(b_xc_y-b_yc_x)"
            + K_
        ).scale(0.72)
        formula.next_to(vecs, DOWN, buff=0.5)
        self.play(Write(formula))

        self.say("مؤلفه‌های b و c را در فرمول جایگذاری می‌کنیم")
        sub = MathTex(
            r"=[(-4)(1)-(2)(2)]"
            + I_
            + r"+[(2)(2)-(-1)(1)]"
            + J_
            + r"+[(-1)(2)-(-4)(2)]"
            + K_
        ).scale(0.72)
        sub.next_to(formula, DOWN, buff=0.3)
        self.play(Write(sub))

        self.say("و ساده می‌کنیم")
        res = MathTex(
            r"\vec b\times\vec c=-8" + I_ + r"+5" + J_ + r"+6" + K_, color=YELLOW
        ).scale(0.85)
        res.next_to(sub, DOWN, buff=0.35)
        self.play(Write(res))
        self.wait(1)

        # بخش دوم
        self.play(FadeOut(formula), FadeOut(sub))
        self.play(res.animate.next_to(vecs, DOWN, buff=0.5))
        self.say(
            "حالا ضرب داخلی a با این بردار: مؤلفه‌های هم‌نام را ضرب و بعد جمع می‌کنیم",
            C_NOTE,
        )

        dot1 = MathTex(
            r"\vec a\cdot(\vec b\times\vec c)=(3"
            + I_
            + r"+3"
            + J_
            + r"-2"
            + K_
            + r")\cdot(-8"
            + I_
            + r"+5"
            + J_
            + r"+6"
            + K_
            + r")"
        ).scale(0.72)
        dot1.next_to(res, DOWN, buff=0.4)
        dot2 = MathTex(r"=(3)(-8)+(3)(5)+(-2)(6)").scale(0.85)
        dot2.next_to(dot1, DOWN, buff=0.3)
        out = boxed(r"=-24+15-12=-21", C_OK, 1.0)
        out.next_to(dot2, DOWN, buff=0.35)

        self.play(Write(dot1))
        self.play(Write(dot2))
        self.play(FadeIn(out, shift=UP * 0.2))
        self.say(
            "نتیجه یک عدد (اسکالر) است: ‎−21؛ قدر مطلقش حجم متوازی‌السطوح ساخته‌شده روی سه بردار است",
            C_NOTE,
            26,
        )
        self.wait(3)


# ======================================================================
# اسلاید ۵: زاویه‌ی قطرهای اصلی مکعب
# ======================================================================
class S5_CubeDiagonals(Narrated3D):
    def construct(self):
        self.camera.background_color = BG
        self.set_camera_orientation(phi=65 * DEGREES, theta=-55 * DEGREES)

        title = fa_title("زاویه‌ی حاده‌ی بین قطرهای اصلی مکعب", 30)
        title.to_corner(UR, buff=0.3)
        self.show_fixed(title)

        a = 2.5
        axes = self.make_axes(RIGHT * 1.8)
        c = axes.c2p

        self.say("یک مکعب به ضلع a داریم که یک رأسش روی مبدأ مختصات است")
        self.play(Create(axes))
        cube = Cube(
            side_length=a,
            fill_opacity=0.08,
            fill_color=BLUE_E,
            stroke_color=WHITE,
            stroke_width=2,
        )
        cube.move_to(c(a / 2, a / 2, a / 2))
        self.play(FadeIn(cube))

        O, A = c(0, 0, 0), c(a, a, a)
        B, C = c(0, 0, a), c(a, a, 0)
        names = {
            "O": (O, c(-0.35, -0.2, -0.2)),
            "A": (A, c(a + 0.1, a + 0.45, a + 0.1)),
            "B": (B, c(-0.3, -0.3, a + 0.25)),
            "C": (C, c(a + 0.35, a + 0.35, -0.2)),
        }
        dots = []
        for n, (p, lp) in names.items():
            dots.append(Dot3D(p, color=YELLOW, radius=0.06))
            t = MathTex(n, color=YELLOW).scale(0.7).move_to(lp)
            self.add_fixed_orientation_mobjects(t)
        self.play(*[FadeIn(d) for d in dots])

        self.say("دو قطر اصلی: OA از مبدأ تا A، و BC از B تا C")
        OA = Arrow3D(O, A, color=C_A)
        BC = Arrow3D(B, C, color=ORANGE)
        self.play(Create(OA))
        self.play(Create(BC))

        # زاویه θ در محل برخورد قطرها (مرکز مکعب)
        M = np.array(c(a / 2, a / 2, a / 2))
        uOA = np.array(A) - np.array(O)
        uBC = np.array(C) - np.array(B)
        arc, mid = angle_arc(M, uOA, uBC, r=0.45, color=WHITE)
        theta_lab = MathTex(r"\theta", color=WHITE).scale(0.8).move_to(mid)
        self.add_fixed_orientation_mobjects(theta_lab)
        self.say("قطرها در مرکز مکعب هم را قطع می‌کنند؛ زاویه‌ی حاده‌ی بینشان θ است")
        self.play(Create(arc), FadeIn(theta_lab))
        self.wait(0.5)

        # محاسبات
        p1 = (
            VGroup(
                MathTex(r"\vec{OA}=a" + I_ + r"+a" + J_ + r"+a" + K_, color=C_A),
                MathTex(r"\vec{BC}=a" + I_ + r"+a" + J_ + r"-a" + K_, color=ORANGE),
            )
            .arrange(DOWN, aligned_edge=LEFT, buff=0.2)
            .scale(0.7)
        )
        p1.to_corner(UL, buff=0.4).shift(DOWN * 0.3)
        self.say(
            "هر بردار = مختصات انتها منهای مختصات ابتدا:  A(a,a,a)−O(0,0,0) و C(a,a,0)−B(0,0,a)"
        )
        self.show_fixed(p1)
        self.wait(0.5)

        p2 = MathTex(
            r"\cos\theta=\frac{\vec{OA}\cdot\vec{BC}}{|\vec{OA}||\vec{BC}|}"
        ).scale(0.7)
        p2.next_to(p1, DOWN, buff=0.35, aligned_edge=LEFT)
        self.say("زاویه‌ی بین دو بردار از رابطه‌ی ضرب داخلی به‌دست می‌آید", C_NOTE)
        self.show_fixed(p2)

        p3 = MathTex(
            r"=\frac{(a)(a)+(a)(a)+(a)(-a)}"
            r"{\sqrt{a^2+a^2+a^2}\,\sqrt{a^2+a^2+(-a)^2}}"
        ).scale(0.62)
        p3.next_to(p2, DOWN, buff=0.3, aligned_edge=LEFT)
        self.say("صورت: ضرب داخلی؛ مخرج: اندازه‌ی دو بردار")
        self.show_fixed(p3)

        p4 = MathTex(r"=\frac{a^2}{(a\sqrt3)(a\sqrt3)}=\frac13").scale(0.7)
        p4.next_to(p3, DOWN, buff=0.3, aligned_edge=LEFT)
        self.say("a² در صورت و ۳a² در مخرج؛ a ساده می‌شود و ‎cosθ = 1/3‎ می‌ماند")
        self.show_fixed(p4)

        out = boxed(
            r"\theta=\cos^{-1}\!\left(\tfrac13\right)\approx 71^\circ", C_OK, 0.8
        )
        out.next_to(p4, DOWN, buff=0.35, aligned_edge=LEFT)
        self.say(
            "پس زاویه‌ی بین قطرهای اصلی هر مکعب حدود ۷۱ درجه است (مستقل از a)", C_NOTE
        )
        self.add_fixed_in_frame_mobjects(out)
        self.remove(out)
        self.play(FadeIn(out, shift=UP * 0.2))

        self.begin_ambient_camera_rotation(rate=0.12)
        self.wait(5)
        self.stop_ambient_camera_rotation()
        self.wait(1)
