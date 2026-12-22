from manim import *
import numpy as np

# ==========================================
# تنظیمات
# ==========================================

config.background_color = "#101827"
config.frame_width = 14.22
config.frame_height = 8

FONT = "Vazirmatn"

BLUE = "#2563EB"
RED = "#DC2626"
GREEN = "#059669"
ORANGE = "#EA580C"
PURPLE = "#9333EA"
YELLOW = "#FACC15"
WHITE = "#F8FAFC"
GRAY = "#94A3B8"


# ==========================================
# توابع کمکی
# ==========================================


def fa(text, size=30, color=WHITE):
    return Text(
        text,
        font=FONT,
        font_size=size,
        color=color,
        weight=NORMAL,
        disable_ligatures=False,
    )


def formula(tex, size=36, color=WHITE):
    return MathTex(tex, font_size=size, color=color)


def heading(text, color=YELLOW):
    obj = fa(text, 36, color)
    obj.to_edge(UP, buff=0.65)
    return obj


# ==========================================
# انیمیشن اصلی
# ==========================================


class AccelerationAnimation(Scene):
    def construct(self):

        # ----------------------------------
        # عنوان
        # ----------------------------------

        title = fa("شتاب و مفاهیم مرتبط", 42, YELLOW)
        subtitle = fa("مفاهیم علمی فیزیک", 27, BLUE)

        group = VGroup(title, subtitle).arrange(DOWN, buff=0.4)

        self.play(Write(title))
        self.play(FadeIn(subtitle, shift=UP))
        self.wait(2)

        self.play(FadeOut(group))

        # ----------------------------------
        # مقدمه
        # ----------------------------------

        title = heading("شتاب چیست؟")

        intro = fa(
            "شتاب یک کمیت برداری است که میزان تغییر سرعت جسم را در واحد زمان نشان می‌دهد.",
            25,
        )
        intro.move_to(ORIGIN)

        self.play(Write(title))
        self.play(Write(intro))
        self.wait(3)

        self.play(FadeOut(title), FadeOut(intro))

        # ----------------------------------
        # شتاب متوسط
        # ----------------------------------

        title = heading("شتاب متوسط", GREEN)

        definition = fa("شتاب متوسط برابر است با تغییر سرعت تقسیم بر بازه زمانی.", 24)
        definition.next_to(title, DOWN, buff=0.8)

        eq = formula(r"a_{\mathrm{avg}}=\frac{\Delta v}{\Delta t}", 42, GREEN)
        eq.move_to(ORIGIN)

        self.play(Write(title))
        self.play(Write(definition))
        self.play(Write(eq))
        self.wait(3)

        self.play(FadeOut(title), FadeOut(definition), FadeOut(eq))

        # ----------------------------------
        # مثال شتاب متوسط
        # ----------------------------------

        title = heading("مثال: محاسبه شتاب متوسط")

        example = fa("سرعت یک خودرو از ۱۰ به ۳۰ متر بر ثانیه می‌رسد.", 24)
        example.next_to(title, DOWN, buff=0.6)

        time_text = fa("این تغییر سرعت در مدت ۵ ثانیه رخ می‌دهد.", 24)
        time_text.next_to(example, DOWN, buff=0.4)

        eq = formula(r"a_{\mathrm{avg}}=\frac{30-10}{5}", 38, GREEN)
        eq.next_to(time_text, DOWN, buff=0.7)

        result = formula(r"a_{\mathrm{avg}}=4\ \mathrm{m/s^2}", 42, YELLOW)
        result.next_to(eq, DOWN, buff=0.5)

        self.play(Write(title))
        self.play(FadeIn(example))
        self.play(FadeIn(time_text))
        self.play(Write(eq))
        self.play(Write(result))
        self.wait(3)

        self.play(*[FadeOut(m) for m in [title, example, time_text, eq, result]])

        # ----------------------------------
        # حرکت شتابدار خودرو
        # ----------------------------------

        title = heading("نمایش حرکت شتابدار")

        path = Line(LEFT * 5, RIGHT * 5, color=GRAY).shift(DOWN * 0.5)

        car = RoundedRectangle(
            width=1.2,
            height=0.65,
            corner_radius=0.15,
            color=RED,
            fill_color=RED,
            fill_opacity=0.8,
        )
        car.move_to(path.get_start())

        wheels = VGroup(
            Circle(radius=0.13, color=WHITE, fill_opacity=1),
            Circle(radius=0.13, color=WHITE, fill_opacity=1),
        )

        wheels[0].move_to(car.get_center() + LEFT * 0.35 + DOWN * 0.35)
        wheels[1].move_to(car.get_center() + RIGHT * 0.35 + DOWN * 0.35)

        self.play(Write(title))
        self.play(Create(path))
        self.play(FadeIn(car), FadeIn(wheels))

        for i in range(3):
            self.play(
                car.animate.shift(RIGHT * 1.5),
                wheels.animate.shift(RIGHT * 1.5),
                run_time=1,
            )

        self.wait(1)

        self.play(FadeOut(title), FadeOut(path), FadeOut(car), FadeOut(wheels))

        # ----------------------------------
        # شتاب لحظه‌ای
        # ----------------------------------

        title = heading("شتاب لحظه‌ای", ORANGE)

        definition = fa("شتاب لحظه‌ای، نرخ تغییر سرعت در یک لحظه مشخص است.", 24)
        definition.next_to(title, DOWN, buff=0.8)

        eq = formula(
            r"a=\lim_{\Delta t\to0}\frac{\Delta v}{\Delta t}"
            r"=\frac{dv}{dt}",
            35,
            ORANGE,
        )
        eq.move_to(ORIGIN)

        self.play(Write(title))
        self.play(FadeIn(definition))
        self.play(Write(eq))
        self.wait(3)

        self.play(FadeOut(title), FadeOut(definition), FadeOut(eq))

        # ----------------------------------
        # شتاب ثابت
        # ----------------------------------

        title = heading("حرکت با شتاب ثابت", PURPLE)

        equations = VGroup(
            formula(r"v=v_0+at", 38),
            formula(r"x=x_0+v_0t+\frac{1}{2}at^2", 38),
            formula(r"v^2=v_0^2+2a(x-x_0)", 38),
        )

        equations.arrange(DOWN, buff=0.65)
        equations.move_to(ORIGIN)

        self.play(Write(title))
        self.play(LaggedStart(*[Write(eq) for eq in equations], lag_ratio=0.5))

        self.wait(4)

        self.play(FadeOut(title), FadeOut(equations))

        # ----------------------------------
        # شتاب مرکزگرا
        # ----------------------------------

        title = heading("شتاب مرکزگرا", RED)

        eq = formula(r"a_c=\frac{v^2}{r}", 42, RED)
        eq.next_to(title, DOWN, buff=0.5)

        circle = Circle(radius=2, color=YELLOW)

        circle.shift(DOWN * 0.7)

        point = Dot(circle.point_from_proportion(0), color=BLUE, radius=0.1)

        center = Dot(circle.get_center(), color=WHITE)

        radius_line = always_redraw(
            lambda: Line(circle.get_center(), point.get_center(), color=GREEN)
        )

        velocity = Arrow(ORIGIN, RIGHT, color=BLUE, buff=0)

        velocity.add_updater(
            lambda m: m.put_start_and_end_on(
                point.get_center(),
                point.get_center()
                + 0.8
                * (
                    circle.point_from_proportion(
                        (angle.get_value() / (2 * PI) + 0.25) % 1
                    )
                    - circle.get_center()
                ),
            )
        )

        angle = ValueTracker(0)

        point.add_updater(
            lambda m: m.move_to(
                circle.get_center()
                + 2
                * np.array([np.cos(angle.get_value()), np.sin(angle.get_value()), 0])
            )
        )

        self.play(Write(title))
        self.play(Write(eq))
        self.play(Create(circle))
        self.play(FadeIn(center), FadeIn(point))
        self.play(Create(radius_line))

        self.play(angle.animate.set_value(2 * PI), run_time=5, rate_func=linear)

        point.clear_updaters()
        velocity.clear_updaters()

        self.wait(1)

        self.play(
            FadeOut(title),
            FadeOut(eq),
            FadeOut(circle),
            FadeOut(center),
            FadeOut(point),
            FadeOut(radius_line),
        )

        # ----------------------------------
        # مقایسه انواع شتاب
        # ----------------------------------

        title = heading("مقایسه انواع شتاب")

        rows = [
            ("شتاب متوسط", r"a_{\mathrm{avg}}=\frac{\Delta v}{\Delta t}"),
            ("شتاب لحظه‌ای", r"a=\frac{dv}{dt}"),
            # ("شتاب مرکزگرا", r"a_c=\frac{v^2}{r}"),
        ]

        table_objects = VGroup()

        for label, expression in rows:
            left = fa(label, 23, BLUE)
            right = formula(expression, 28, WHITE)

            row = VGroup(left, right).arrange(RIGHT, buff=1.2)

            table_objects.add(row)

        table_objects.arrange(DOWN, buff=0.8)

        table_objects.move_to(ORIGIN)

        self.play(Write(title))

        self.play(
            LaggedStart(
                *[FadeIn(row, shift=UP * 0.2) for row in table_objects], lag_ratio=0.4
            )
        )

        self.wait(4)

        self.play(FadeOut(title), FadeOut(table_objects))

        # ----------------------------------
        # نتیجه گیری
        # ----------------------------------

        # conclusion = fa("شتاب یکی از مفاهیم بنیادی در توصیف حرکت اجسام است.", 27, GREEN)

        # self.play(Write(conclusion))
        # self.wait(3)

        # self.play(FadeOut(conclusion))

        # # ----------------------------------
        # # پایان
        # # ----------------------------------

        # final = fa("موفق باشید!", 48, YELLOW)

        # self.play(FadeIn(final, scale=1.3))

        self.wait(3)

        self.play(FadeOut(final))
