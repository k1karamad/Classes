
from manim import *
import numpy as np
import arabic_reshaper
from bidi.algorithm import get_display


# ==================================================
# Persian text
# ==================================================

def fa(text):
    reshaped = arabic_reshaper.reshape(text)
    return get_display(reshaped, base_dir="R")


def FText(text, **kwargs):
    return Text(
        fa(text),
        font="Vazirmatn",
        **kwargs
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


class HookesLaw(Scene):

    def construct(self):

        self.camera.background_color = BG

        # Physical parameters
        k = 100                 # N/m
        g = 9.8                 # m/s^2

        # ==================================================
        # 1. Introduction
        # ==================================================

        title = FText(
            "قانون هوک و رفتار فنر",
            font_size=38,
            color=INK,
            weight=BOLD
        ).to_edge(UP, buff=0.3)

        subtitle = FText(
            "بررسی رابطه نیروی وارد شده و تغییر طول فنر",
            font_size=23,
            color=GRAY
        ).next_to(title, DOWN, buff=0.15)

        self.play(Write(title))
        self.play(FadeIn(subtitle))
        self.wait(1)

        self.play(
            FadeOut(subtitle),
            title.animate.scale(0.8).to_edge(UP, buff=0.2)
        )

        # ==================================================
        # 2. Spring setup
        # ==================================================

        anchor_x = -3.2
        anchor_y = 2.7
        spring_x = anchor_x

        anchor = Line(
            [-4.0, anchor_y, 0],
            [-2.4, anchor_y, 0],
            color=INK,
            stroke_width=7
        )

        support = Line(
            [spring_x, anchor_y, 0],
            [spring_x, anchor_y + 0.35, 0],
            color=INK,
            stroke_width=5
        )

        spring_label = FText(
            "فنر",
            font_size=25,
            color=BLUE
        ).move_to([-2.1, 1.8, 0])

        extension = ValueTracker(0.0)

        natural_length = 1.45
        visual_scale = 18.0
        mass_height = 0.45
        mass_width = 0.75

        def spring_bottom():
            return anchor_y - natural_length - visual_scale * extension.get_value()

        def make_spring():
            bottom = spring_bottom()

            n = 18
            amplitude = 0.18

            points = [
                np.array([spring_x, anchor_y, 0]),
                np.array([spring_x, anchor_y - 0.12, 0])
            ]

            usable_length = anchor_y - 0.12 - bottom

            for i in range(1, n + 1):
                y = anchor_y - 0.12 - usable_length * i / n
                x = spring_x + amplitude * (1 if i % 2 else -1)

                points.append(np.array([x, y, 0]))

            points.append(np.array([spring_x, bottom, 0]))

            return VMobject(
                color=BLUE,
                stroke_width=4
            ).set_points_as_corners(points)

        spring = always_redraw(make_spring)

        def make_mass():
            bottom = spring_bottom()

            return RoundedRectangle(
                width=mass_width,
                height=mass_height,
                corner_radius=0.08,
                fill_color=ORANGE,
                fill_opacity=1,
                stroke_color=INK,
                stroke_width=2
            ).move_to([
                spring_x,
                bottom - mass_height / 2,
                0
            ])

        mass = always_redraw(make_mass)

        initial_length_label = MathTex(
            r"L_0",
            color=BLUE,
            font_size=32
        ).next_to(spring, LEFT, buff=0.35)

        self.play(
            Create(anchor),
            Create(support),
            Create(spring),
            FadeIn(mass),
            FadeIn(spring_label)
        )

        self.wait(1)

        # ==================================================
        # 3. Natural length
        # ==================================================

        explanation = FText(
            "در ابتدا فنر در حالت تعادل و بدون تغییر طول است.",
            font_size=22,
            color=INK
        ).to_edge(DOWN, buff=0.45)

        self.play(
            FadeIn(initial_length_label),
            Write(explanation)
        )

        self.wait(2)

        self.play(
            FadeOut(explanation),
            FadeOut(initial_length_label)
        )

        # ==================================================
        # 4. Attach a mass
        # ==================================================

        mass_text = FText(
            "با آویزان کردن وزنه، فنر کشیده می شود.",
            font_size=23,
            color=INK
        ).to_edge(DOWN, buff=0.4)

        self.play(Write(mass_text))

        self.play(
            extension.animate.set_value(0.015),
            run_time=2
        )

        self.wait(1)

        self.play(FadeOut(mass_text))

        # ==================================================
        # 5. Forces on the mass
        # ==================================================

        def mass_center():
            return np.array([
                spring_x,
                spring_bottom() - mass_height / 2,
                0
            ])

        weight_arrow = always_redraw(
            lambda: Arrow(
                mass_center() + RIGHT * 0.7,
                mass_center() + RIGHT * 0.7 + DOWN * 0.9,
                color=RED,
                buff=0,
                stroke_width=5
            )
        )

        spring_force_arrow = always_redraw(
            lambda: Arrow(
                mass_center() + LEFT * 0.7,
                mass_center() + LEFT * 0.7 + UP * 0.9,
                color=GREEN,
                buff=0,
                stroke_width=5
            )
        )

        weight_label = MathTex(
            r"mg",
            color=RED,
            font_size=32
        ).move_to([-1.9, -0.5, 0])

        spring_force_label = MathTex(
            r"F_s",
            color=GREEN,
            font_size=32
        ).move_to([-4.4, -0.5, 0])

        force_explanation = FText(
            "وزنه به سمت پایین و فنر نیروی بازگرداننده به سمت بالا وارد می کند.",
            font_size=21,
            color=INK
        ).to_edge(DOWN, buff=0.35)

        self.play(
            GrowArrow(weight_arrow),
            GrowArrow(spring_force_arrow),
            Write(weight_label),
            Write(spring_force_label),
            FadeIn(force_explanation)
        )

        self.wait(2)

        # ==================================================
        # 6. Hooke's law
        # ==================================================

        self.play(
            FadeOut(force_explanation),
            FadeOut(weight_label),
            FadeOut(spring_force_label),
            FadeOut(weight_arrow),
            FadeOut(spring_force_arrow)
        )

        hooke_title = FText(
            "قانون هوک",
            font_size=30,
            color=INK,
            weight=BOLD
        ).move_to([2.5, 1.8, 0])

        hooke_formula = MathTex(
            r"\boxed{F_s=-kx}",
            color=BLUE,
            font_size=48
        ).next_to(hooke_title, DOWN, buff=0.35)

        formula_explanation = VGroup(
            MathTex(r"F_s:", color=GREEN),
            FText("نیروی بازگرداننده", font_size=20, color=INK),
            MathTex(r"k:", color=BLUE),
            FText("ثابت فنر", font_size=20, color=INK),
            MathTex(r"x:", color=ORANGE),
            FText("تغییر طول فنر", font_size=20, color=INK)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)

        formula_explanation.next_to(
            hooke_formula,
            DOWN,
            buff=0.35
        ).align_to(hooke_formula, LEFT)

        self.play(
            FadeIn(hooke_title),
            Write(hooke_formula)
        )

        self.play(FadeIn(formula_explanation))
        self.wait(3)

        self.play(
            FadeOut(hooke_title),
            FadeOut(hooke_formula),
            FadeOut(formula_explanation)
        )

        # ==================================================
        # 7. Increasing the mass
        # ==================================================

        experiment_title = FText(
            "آزمایش: افزایش جرم و تغییر طول فنر",
            font_size=27,
            color=INK
        ).move_to([2.4, 2.0, 0])

        mass_value = DecimalNumber(
            0,
            num_decimal_places=2,
            color=ORANGE,
            font_size=30
        )

        force_value = DecimalNumber(
            0,
            num_decimal_places=2,
            color=RED,
            font_size=30
        )

        x_value = DecimalNumber(
            0,
            num_decimal_places=3,
            color=BLUE,
            font_size=30
        )

        mass_value.add_updater(
            lambda m: m.set_value(
                k * extension.get_value() / g
            )
        )

        force_value.add_updater(
            lambda m: m.set_value(
                k * extension.get_value()
            )
        )

        x_value.add_updater(
            lambda m: m.set_value(
                extension.get_value()
            )
        )

        mass_row = VGroup(
            FText("جرم (kg):", font_size=21, color=INK),
            mass_value
        ).arrange(RIGHT, buff=0.2)

        force_row = VGroup(
            FText("نیرو (N):", font_size=21, color=INK),
            force_value
        ).arrange(RIGHT, buff=0.2)

        extension_row = VGroup(
            FText("تغییر طول (m):", font_size=21, color=INK),
            x_value
        ).arrange(RIGHT, buff=0.2)

        data_panel = VGroup(
            mass_row,
            force_row,
            extension_row
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)

        data_panel.move_to([2.7, 0.4, 0])

        self.play(
            Write(experiment_title),
            FadeIn(data_panel)
        )

        self.play(
            extension.animate.set_value(0.0098),
            run_time=2
        )
        self.wait(1)

        self.play(
            extension.animate.set_value(0.0196),
            run_time=2
        )
        self.wait(1)

        self.play(
            extension.animate.set_value(0.0294),
            run_time=2
        )
        self.wait(2)

        mass_value.clear_updaters()
        force_value.clear_updaters()
        x_value.clear_updaters()

        self.play(
            FadeOut(experiment_title),
            FadeOut(data_panel)
        )

        # ==================================================
        # 8. Force versus extension graph
        # ==================================================

        graph_title = FText(
            "نمودار نیرو بر حسب تغییر طول",
            font_size=29,
            color=INK
        ).to_edge(UP, buff=0.9)

        axes = Axes(
            x_range=[0, 0.06, 0.01],
            y_range=[0, 6, 1],
            x_length=7,
            y_length=4.2,
            axis_config={
                "color": INK,
                "include_numbers": True,
                "font_size": 22
            },
            tips=True
        ).move_to(DOWN * 0.25)

        x_label = MathTex(
            r"x\ (m)",
            color=BLUE,
            font_size=28
        ).next_to(axes.x_axis, DOWN)

        y_label = MathTex(
            r"F\ (N)",
            color=RED,
            font_size=28
        ).next_to(axes.y_axis, LEFT)

        graph = axes.plot(
            lambda x: k * x,
            x_range=[0, 0.06],
            color=BLUE,
            stroke_width=5
        )

        graph_points = VGroup(*[
            Dot(
                axes.c2p(x, k*x),
                color=ORANGE,
                radius=0.07
            )
            for x in [0.0098, 0.0196, 0.0294]
        ])

        self.play(
            Write(graph_title),
            Create(axes),
            FadeIn(x_label),
            FadeIn(y_label)
        )

        self.play(Create(graph))
        self.play(FadeIn(graph_points))
        self.wait(1)

        # ==================================================
        # 9. Slope of graph
        # ==================================================

        slope_formula = MathTex(
            r"k=\frac{\Delta F}{\Delta x}",
            color=GREEN,
            font_size=40
        ).to_edge(DOWN, buff=0.45)

        slope_value = MathTex(
            r"k=\frac{2.94}{0.0294}"
            r"=100\ \mathrm{N/m}",
            color=INK,
            font_size=36
        ).next_to(slope_formula, UP, buff=0.2)

        self.play(Write(slope_formula))
        self.play(Write(slope_value))
        self.wait(3)

        self.play(
            FadeOut(graph_title),
            FadeOut(axes),
            FadeOut(graph),
            FadeOut(graph_points),
            FadeOut(x_label),
            FadeOut(y_label),
            FadeOut(slope_formula),
            FadeOut(slope_value)
        )

        # ==================================================
        # 10. Elastic potential energy
        # ==================================================

        energy_title = FText(
            "انرژی پتانسیل کشسانی",
            font_size=32,
            color=INK,
            weight=BOLD
        ).move_to(UP * 1.4)

        energy_formula = MathTex(
            r"\boxed{U_s=\frac{1}{2}kx^2}",
            color=GREEN,
            font_size=52
        ).next_to(energy_title, DOWN, buff=0.5)

        energy_description = FText(
            "انرژی ذخیره شده در فنر به مربع تغییر طول وابسته است.",
            font_size=23,
            color=INK
        ).next_to(energy_formula, DOWN, buff=0.5)

        self.play(
            Write(energy_title),
            Write(energy_formula),
            FadeIn(energy_description)
        )

        self.wait(3)

        # ==================================================
        # 11. Final summary
        # ==================================================

        self.play(
            FadeOut(energy_title),
            FadeOut(energy_formula),
            FadeOut(energy_description),
            FadeOut(spring),
            FadeOut(mass),
            FadeOut(anchor),
            FadeOut(support),
            FadeOut(spring_label),
            FadeOut(title)
        )

        final_title = FText(
            "جمع بندی قانون هوک",
            font_size=35,
            color=INK,
            weight=BOLD
        ).to_edge(UP, buff=0.5)

        final_equations = VGroup(
            MathTex(r"F_s=-kx", color=BLUE, font_size=42),
            MathTex(r"F=kx", color=RED, font_size=42),
            MathTex(r"U_s=\frac{1}{2}kx^2", color=GREEN, font_size=42)
        ).arrange(DOWN, buff=0.5)

        final_equations.move_to(ORIGIN)

        final_note = FText(
            "قانون هوک در محدوده الاستیک فنر معتبر است.",
            font_size=23,
            color=GRAY
        ).to_edge(DOWN, buff=0.5)

        self.play(
            Write(final_title),
            LaggedStart(
                *[Write(eq) for eq in final_equations],
                lag_ratio=0.5
            )
        )

        self.play(FadeIn(final_note))
        self.wait(4)
