from manim import *
import numpy as np

# قالب اختصاصی XeLaTeX و XePersian
PERSIAN_TEMPLATE = TexTemplate(
    tex_compiler="xelatex",
    output_format=".xdv",
    preamble=r"""
\usepackage{amsmath}
\usepackage{xepersian}
\settextfont{IRNazli}
\setlatintextfont{Latin Modern Roman}
""",
)


def fa(text, size=32, color=WHITE):
    return Tex(
        r"\begin{RTL}" + text.replace("\n", r"\\") + r"\end{RTL}",
        tex_template=PERSIAN_TEMPLATE,
        font_size=size,
        color=color,
    )


# ==================================================
# Colors and configuration
# ==================================================

BG = "#F8FAFC"
INK = "#172033"
BLUE = "#2563EB"
RED = "#DC2626"
GREEN = "#059669"
ORANGE = "#EA580C"
GRAY = "#64748B"
PURPLE = "#9333EA"

# تنظیمات ظاهری
FONT = "Vazirmatn"
config.background_color = "#101827"



class VelocityAnimation(Scene):
    def construct(self):

        # --------------------------------------------------
        # 1. عنوان اصلی
        # --------------------------------------------------

        title = fa("سرعت، سرعت لحظه‌ای و سرعت متوسط", size=38, color=YELLOW)

        subtitle = fa("مفاهیم علمی فیزیک", size=26, color=BLUE)

        subtitle.next_to(title, DOWN, buff=0.4)

        self.play(Write(title))
        self.wait(1)

        self.play(title.animate.to_edge(UP, buff=0.8))
        self.play(FadeIn(subtitle, shift=UP))
        self.wait(2)

        self.play(FadeOut(title), FadeOut(subtitle))

        # --------------------------------------------------
        # 2. مقدمه
        # --------------------------------------------------

        intro = fa(
            "سرعت: آهنگ تغییرات مکان یک جسم نسبت به زمان\n"
            "سرعت یک کمیت برداری است.",
            size=27,
        )

        self.play(Write(intro))
        self.wait(3)
        self.play(FadeOut(intro))

        # --------------------------------------------------
        # 3. سرعت متوسط
        # --------------------------------------------------

        avg_title = fa("سرعت متوسط", size=34, color=GREEN)

        avg_title.to_edge(UP, buff=0.8)

        avg_formula = MathTex(
            r"\vec{v}_{avg}=\frac{\Delta\vec{x}}{\Delta t}", font_size=48, color=GREEN
        )

        avg_formula.move_to(UP * 0.8)

        avg_description = fa(
            "سرعت متوسط برابر است با نسبت تغییر مکان به زمان سپری‌شده.", size=24
        )

        avg_description.next_to(avg_formula, DOWN, buff=0.6)

        self.play(Write(avg_title))
        self.play(Write(avg_formula))
        self.play(FadeIn(avg_description))
        self.wait(3)

        self.play(FadeOut(avg_title), FadeOut(avg_formula), FadeOut(avg_description))

        # --------------------------------------------------
        # 4. مثال سرعت متوسط
        # --------------------------------------------------

        example = fa(
            "مثال: خودرویی در مدت ۵ ثانیه،\nدر مسیر مستقیم ۱۰۰ متر جابه‌جا می‌شود.",
            size=26,
        )

        self.play(Write(example))
        self.wait(2)
        self.play(FadeOut(example))

        # --------------------------------------------------
        # 5. نمایش حرکت خودرو
        # --------------------------------------------------

        path = Line(LEFT * 4.5, RIGHT * 4.5, color=GRAY)

        car = RoundedRectangle(
            width=0.9,
            height=0.5,
            corner_radius=0.12,
            color=RED,
            fill_color=RED,
            fill_opacity=0.9,
        )

        car.move_to(LEFT * 4)

        wheels = VGroup(
            *[
                Circle(radius=0.12, color=WHITE, fill_opacity=1).move_to(
                    car.get_center() + offset
                )
                for offset in [LEFT * 0.25 + DOWN * 0.3, RIGHT * 0.25 + DOWN * 0.3]
            ]
        )

        vehicle = VGroup(car, wheels)

        self.play(Create(path))
        self.play(FadeIn(vehicle))

        self.play(vehicle.animate.shift(RIGHT * 8), run_time=5, rate_func=linear)

        self.wait(1)

        # --------------------------------------------------
        # 6. محاسبه سرعت متوسط
        # --------------------------------------------------

        avg_calc = MathTex(
            r"v_{avg}=\frac{100}{5}", r"=20\,\mathrm{m/s}", font_size=42, color=GREEN
        )

        avg_calc.move_to(ORIGIN)

        self.play(Write(avg_calc))
        self.wait(3)

        self.play(FadeOut(vehicle), FadeOut(path), FadeOut(avg_calc))

        # --------------------------------------------------
        # 7. سرعت لحظه‌ای
        # --------------------------------------------------

        instant_title = fa("سرعت لحظه‌ای", size=34, color=ORANGE)

        instant_title.to_edge(UP, buff=0.8)

        instant_formula = MathTex(
            r"\vec{v}(t)=\lim_{\Delta t\to 0}"
            r"\frac{\Delta\vec{x}}{\Delta t}",
            font_size=42,
            color=ORANGE,
        )

        instant_formula.move_to(UP * 0.8)

        instant_description = fa("سرعت لحظه‌ای، سرعت جسم در یک لحظه مشخص است.", size=25)

        instant_description.next_to(instant_formula, DOWN, buff=0.7)

        self.play(Write(instant_title))
        self.play(Write(instant_formula))
        self.play(FadeIn(instant_description))
        self.wait(3)

        self.play(
            FadeOut(instant_title),
            FadeOut(instant_formula),
            FadeOut(instant_description),
        )

        # --------------------------------------------------
        # 8. مثال سرعت لحظه‌ای
        # --------------------------------------------------

        example2 = fa(
            "مثال: خودرویی در لحظه موردنظر\nبا سرعت ۱۵ متر بر ثانیه حرکت می‌کند.",
            size=26,
        )

        self.play(Write(example2))
        self.wait(2)
        self.play(FadeOut(example2))

        velocity_vector = Arrow(LEFT * 2, RIGHT * 2, color=BLUE, buff=0, stroke_width=7)

        vector_label = MathTex(r"\vec{v}", color=BLUE, font_size=40)

        vector_label.next_to(velocity_vector, UP)

        self.play(GrowArrow(velocity_vector), Write(vector_label))

        self.wait(2)

        instant_calc = MathTex(r"v=15\,\mathrm{m/s}", font_size=44, color=ORANGE)

        instant_calc.next_to(velocity_vector, DOWN, buff=0.8)

        self.play(Write(instant_calc))
        self.wait(3)

        self.play(
            FadeOut(velocity_vector), FadeOut(vector_label), FadeOut(instant_calc)
        )

        # --------------------------------------------------
        # 9. مقایسه سرعت متوسط و لحظه‌ای
        # --------------------------------------------------

        comparison_title = fa("مقایسه سرعت متوسط و سرعت لحظه‌ای", size=32, color=PURPLE)

        comparison_title.to_edge(UP, buff=0.6)

        self.play(Write(comparison_title))

        # سرستون‌ها
        header = VGroup(
            fa("کمیت", 23, YELLOW),
            fa("تعریف", 23, YELLOW),
            fa("رابطه ریاضی", 23, YELLOW),
        ).arrange(RIGHT, buff=1.3)

        header.move_to(UP * 1.5)

        row1 = VGroup(
            fa("سرعت متوسط", 21, GREEN),
            fa("تغییر مکان بر زمان", 19),
            MathTex(r"\frac{\Delta x}{\Delta t}", font_size=30),
        ).arrange(RIGHT, buff=0.9)

        row2 = VGroup(
            fa("سرعت لحظه‌ای", 21, ORANGE),
            fa("سرعت در یک لحظه", 19),
            MathTex(r"\frac{dx}{dt}", font_size=30),
        ).arrange(RIGHT, buff=0.9)

        row1.move_to(ORIGIN)
        row2.move_to(DOWN * 1.2)

        separator1 = Line(LEFT * 5, RIGHT * 5, color=GRAY).move_to(UP * 0.85)

        separator2 = Line(LEFT * 5, RIGHT * 5, color=GRAY).move_to(DOWN * 0.6)

        self.play(FadeIn(header))
        self.play(Create(separator1))
        self.play(FadeIn(row1))
        self.play(Create(separator2))
        self.play(FadeIn(row2))

        self.wait(4)

        self.play(
            FadeOut(comparison_title),
            FadeOut(header),
            FadeOut(row1),
            FadeOut(row2),
            FadeOut(separator1),
            FadeOut(separator2),
        )

        # --------------------------------------------------
        # 10. نتیجه‌گیری
        # --------------------------------------------------

        conclusion_title = fa("نتیجه‌گیری", size=36, color=YELLOW)

        conclusion = fa(
            "در حرکت مستقیم یکنواخت، سرعت متوسط\nو سرعت لحظه‌ای با یکدیگر برابر هستند.",
            size=27,
            color=GREEN,
        )

        conclusion_title.shift(UP * 1.2)
        conclusion.next_to(conclusion_title, DOWN, buff=0.8)

        self.play(Write(conclusion_title))
        self.play(FadeIn(conclusion, shift=UP))
        self.wait(4)

        self.play(FadeOut(conclusion_title), FadeOut(conclusion))

        # --------------------------------------------------
        # 11. پایان
        # --------------------------------------------------

        final_message = fa(" ", size=48, color=YELLOW)

        self.play(Write(final_message), run_time=2)

        self.wait(3)

        self.play(FadeOut(final_message))
