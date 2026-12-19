from manim import *
import numpy as np
import arabic_reshaper
from bidi.algorithm import get_display


def fa(text):
    reshaper = arabic_reshaper.ArabicReshaper(
        configuration={
            "delete_harakat": False,
            "support_ligatures": True,
        }
    )

    reshaped = reshaper.reshape(text)

    return get_display(reshaped, base_dir="R")


# --------------------------------------------------
# Colors
# --------------------------------------------------
BG = "#F8FAFC"
INK = "#172033"
BLUE = "#2563EB"
RED = "#DC2626"
GREEN = "#059669"
ORANGE = "#EA580C"
PURPLE = "#C026D3"
CYAN = "#38BDF8"
GRf_y = "#64748B"


class VectorDecomposition3D(Scene):
    def construct(self):

        self.camera.background_color = BG

        # Vector components
        f_x = 1
        f_y = 3
        f_z = 2

        # Oblique projection basis vectors
        ex = np.array([-0.55, -0.75, 0])
        ey = np.array([1.0, -0.12, 0])
        ez = np.array([0, 1.05, 0])

        O = np.array([2.0, -0.65, 0])
        X = O + f_x * ex
        Q = X + f_y * ey
        P = Q + f_z * ez
        Y = O + f_y * ey

        # --------------------------------------------------
        # Title
        # --------------------------------------------------
        title = Text(
            "تجزیه بردار در دستگاه مختصات سه بعدی", font_size=34, color=INK, weight=BOLD
        ).to_edge(UP, buff=0.25)

        underline = Line(
            title.get_left(), title.get_right(), color=CYAN, stroke_width=3
        ).next_to(title, DOWN, buff=0.12)

        self.play(Write(title), Create(underline))
        self.wait(0.7)

        # --------------------------------------------------
        # Coordinate axes
        # --------------------------------------------------
        x_axis = Arrow(O, O + 3.2 * ex, color=CYAN, buff=0, stroke_width=5)

        y_axis = Arrow(O, O + 3.0 * ey, color=CYAN, buff=0, stroke_width=4)

        z_axis = Arrow(O, O + 2.8 * ez, color=CYAN, buff=0, stroke_width=4)

        labels = VGroup(
            MathTex("x", color=INK).next_to(x_axis.get_end(), DOWN),
            MathTex("y", color=INK).next_to(y_axis.get_end(), RIGHT),
            MathTex("z", color=INK).next_to(z_axis.get_end(), UP),
            MathTex("O", color=INK).next_to(O, LEFT),
        )

        self.play(
            GrowArrow(x_axis), GrowArrow(y_axis), GrowArrow(z_axis), FadeIn(labels)
        )
        self.wait(0.5)

        # --------------------------------------------------
        # Vector OP
        # --------------------------------------------------
        vector_F = Arrow(
            O,
            P,
            color=PURPLE,
            buff=0,
            stroke_width=7,
            max_tip_length_to_length_ratio=0.13,
        )

        label_a = MathTex(r"\vec F", color=PURPLE, font_size=38).next_to(
            vector_F.get_center(), UP, buff=0.15
        )

        point_P = Dot(P, color=INK, radius=0.07)
        label_P = MathTex("P", color=INK).next_to(P, UP)

        self.play(GrowArrow(vector_F), FadeIn(point_P), Write(label_a), Write(label_P))

        self.wait(1)

        # --------------------------------------------------
        # Projection on xy plane
        # --------------------------------------------------
        projection = DashedLine(
            P, Q, dash_length=0.08, dashed_ratio=0.5, color=GRAY, stroke_width=2.5
        )

        point_Q = Dot(Q, color=INK, radius=0.07)
        label_Q = MathTex("Q", color=INK).next_to(Q, DOWN)

        vector_OQ = Arrow(O, Q, color=GREEN, buff=0, stroke_width=5)

        self.play(
            Create(projection), FadeIn(point_Q), Write(label_Q), GrowArrow(vector_OQ)
        )

        self.wait(0.7)

        # --------------------------------------------------
        # Components along x, y and z
        # --------------------------------------------------
        component_x = DashedLine(O, X, color=RED, buff=0, stroke_width=6)
        component_y = DashedLine(O, Y, color=ORANGE, buff=0, stroke_width=6)
        component_y = DashedLine(X, Q, color=ORANGE, buff=0, stroke_width=6)
        component_z = DashedLine(Q, P, color=BLUE, buff=0, stroke_width=6)

        lx = MathTex("a_x", color=RED).next_to(component_x.get_center(), LEFT, buff=0.1)

        ly = MathTex("a_y", color=ORANGE).next_to(
            component_y.get_center(), DOWN, buff=0.1
        )

        lz = MathTex("a_z", color=BLUE).next_to(
            component_z.get_center(), RIGHT, buff=0.1
        )

        # Convert component arrows into dashed helper lines
        component_x_dashed = DashedLine(
            O, X, dash_length=0.08, color=RED, stroke_width=3
        )

        component_y_dashed = DashedLine(
            X, Q, dash_length=0.08, color=ORANGE, stroke_width=3
        )

        component_z_dashed = DashedLine(
            Q, P, dash_length=0.08, color=BLUE, stroke_width=3
        )

        self.play(Create(component_x_dashed), Write(lx))
        self.play(Create(component_y_dashed), Write(ly))
        self.play(Create(component_z_dashed), Write(lz))

        self.wait(1)

        # --------------------------------------------------
        # Direction angles
        # --------------------------------------------------
        angle_text = Text(
            "زاویه های بردار با محورهای مختصات", font_size=23, color=INK
        ).move_to(LEFT * 3.6 + UP * 1.65)

        angles = MathTex(
            r"\alpha,\quad \beta,\quad \gamma", color=PURPLE, font_size=35
        ).next_to(angle_text, DOWN, buff=0.2)

        self.play(FadeIn(angle_text), Write(angles))

        # --------------------------------------------------
        # Direction cosines
        # --------------------------------------------------
        cosine_title = Text(
            "کسینوس های هادی", font_size=25, color=INK, weight=BOLD
        ).move_to(LEFT * 3.6 + UP * 0.45)

        cosine_formula = MathTex(
            r"\begin{aligned}"
            r"F_x &= F\cos\alpha\\"
            r"F_y &= F\cos\beta\\"
            r"F_z &= F\cos\gamma"
            r"\end{aligned}",
            color=INK,
            font_size=31,
        ).next_to(cosine_title, DOWN, buff=0.25)

        self.play(FadeIn(cosine_title), Write(cosine_formula))

        self.wait(1)

        # --------------------------------------------------
        # Vector decomposition
        # --------------------------------------------------
        formula1 = MathTex(
            r"\overrightarrow{OQ}"
            r"=F_x\hat{i}+F_y\hat{j}",
            color=INK,
            font_size=31,
        ).move_to(LEFT * 3.5 + DOWN * 1.55)

        formula2 = MathTex(
            r"\vec F=\overrightarrow{OP}"
            r"=\overrightarrow{OQ}"
            r"+\overrightarrow{QP}",
            color=INK,
            font_size=27,
        ).next_to(formula1, DOWN, buff=0.25)

        self.play(Write(formula1))
        self.wait(0.8)
        self.play(Write(formula2))
        self.wait(1)

        # --------------------------------------------------
        # Final result
        # --------------------------------------------------
        final_formula = MathTex(
            r"\boxed{\vec F="
            r"F_x\hat{i}+F_y\hat{j}+F_z\hat{k}}",
            color=GREEN,
            font_size=39,
        ).move_to(DOWN * 3.1)

        final_background = BackgroundRectangle(
            final_formula, color=BG, fill_opacity=0.95, buff=0.18
        )

        self.play(FadeIn(final_background), Write(final_formula))

        self.wait(3)
