from manim import *
import numpy as np


class VectorIntroduction(Scene):
    # ---------- helpers ----------
    def title_card(self, text, size=36, wait=2):
        """Full-screen title card (covers whatever is behind it)."""
        cover = Rectangle(
            width=config.frame_width, height=config.frame_height,
            fill_color=BLACK, fill_opacity=1, stroke_width=0,
        )
        title = Text(text, font_size=size)
        self.play(FadeIn(cover, run_time=0.3), Write(title))
        self.wait(wait)
        self.play(FadeOut(title), FadeOut(cover, run_time=0.3))

    def section(self, title, keep=()):
        """Fade out everything except the axes (and `keep`), then show a title card."""
        protected = list(self.persistent) + list(keep)
        others = [m for m in self.mobjects if m not in protected]
        if others:
            self.play(*[FadeOut(m) for m in others])
        self.title_card(title)

    # ---------- scene ----------
    def construct(self):
        self.persistent = []

        # Title
        self.title_card("Vectors: A Complete Introduction", 48)

        # Part 1: What is a vector?
        self.title_card("What is a Vector?")

        scalar = Text("Scalar: A quantity with only magnitude", font_size=24)
        vector = Text("Vector: A quantity with both magnitude and direction", font_size=24)
        self.play(Write(scalar))
        self.wait(1)
        self.play(Transform(scalar, vector))
        self.wait(2)
        self.play(FadeOut(scalar))

        # Part 2: Vector representation
        self.title_card("Vector Representation")

        # Equal unit length on both axes (0.9 screen units per 1 coordinate unit),
        # so angles on screen match the real angles.
        axes = Axes(
            x_range=[-7, 7, 1],
            y_range=[-3, 3, 1],
            x_length=12.6,
            y_length=5.4,
            axis_config={"color": WHITE},
            tips=True,
        ).shift(DOWN * 0.3)
        axes_labels = axes.get_axis_labels(x_label="x", y_label="y")
        self.persistent = [axes, axes_labels]

        self.play(Create(axes), Write(axes_labels))
        self.wait(2)

        vector_arrow = Arrow(axes.c2p(0, 0), axes.c2p(3, 2), buff=0, color=YELLOW)
        vector_label = MathTex(r"\vec{v} = (3, 2)").next_to(vector_arrow, UR)
        self.play(Create(vector_arrow))
        self.play(Write(vector_label))
        self.wait(3)

        # Part 3: Vector components
        self.section("Vector Components", keep=[vector_arrow, vector_label])

        x_component = Arrow(axes.c2p(0, 0), axes.c2p(3, 0), buff=0, color=BLUE)
        y_component = Arrow(axes.c2p(3, 0), axes.c2p(3, 2), buff=0, color=RED)
        x_label = Tex(r"$x$-component: 3").next_to(x_component, DOWN)
        y_label = Tex(r"$y$-component: 2").next_to(y_component, RIGHT)

        self.play(Create(x_component), Write(x_label))
        self.wait(1)
        self.play(Create(y_component), Write(y_label))
        self.wait(3)

        keep_vec = [vector_arrow, vector_label, x_component, y_component, x_label, y_label]

        # Part 4: Vector magnitude
        self.section("Vector Magnitude", keep=keep_vec)

        mag_formula = MathTex(r"|\vec{v}| = \sqrt{x^2 + y^2}").scale(0.8).to_edge(UP)
        mag_value = MathTex(
            r"|\vec{v}| = \sqrt{3^2 + 2^2} = \sqrt{13} \approx 3.6"
        ).scale(0.8).next_to(mag_formula, DOWN)
        self.play(Write(mag_formula))
        self.wait(1)
        self.play(Write(mag_value))
        self.wait(3)

        # Part 5: Vector direction
        self.section("Vector Direction", keep=keep_vec)

        # Angle() takes two Lines (not three points).
        angle = Angle(
            Line(axes.c2p(0, 0), axes.c2p(3, 0)),
            Line(axes.c2p(0, 0), axes.c2p(3, 2)),
            radius=0.5, color=GREEN,
        )
        angle_label = MathTex(
            r"\theta = \arctan\left(\frac{2}{3}\right) \approx 33.7^\circ"
        ).scale(0.8).to_edge(UP)
        self.play(Create(angle), Write(angle_label))
        self.wait(3)

        # Part 6: Vector addition
        self.section("Vector Addition")

        v1 = Arrow(axes.c2p(0, 0), axes.c2p(2, 1), buff=0, color=BLUE)
        v2 = Arrow(axes.c2p(2, 1), axes.c2p(4, 3), buff=0, color=RED)
        result = Arrow(axes.c2p(0, 0), axes.c2p(4, 3), buff=0, color=YELLOW)
        self.play(Create(v1))
        self.wait(1)
        self.play(Create(v2))
        self.wait(1)
        self.play(Create(result))
        self.wait(2)

        # Part 7: Vector subtraction (A - B, with A = (2,1), B = (4,3))
        self.section("Vector Subtraction")

        v1_sub = Arrow(axes.c2p(0, 0), axes.c2p(2, 1), buff=0, color=BLUE)
        v2_sub = Arrow(axes.c2p(0, 0), axes.c2p(4, 3), buff=0, color=RED)
        # difference vector drawn from the tip of B to the tip of A
        v_diff = Arrow(axes.c2p(4, 3), axes.c2p(2, 1), buff=0, color=GREEN)
        # A - B = (-2, -2), drawn from the origin
        result_sub = Arrow(axes.c2p(0, 0), axes.c2p(-2, -2), buff=0, color=YELLOW)

        self.play(Create(v1_sub))
        self.wait(1)
        self.play(Create(v2_sub))
        self.wait(1)
        self.play(Transform(v2_sub, v_diff))
        self.wait(1)
        self.play(Create(result_sub))
        self.wait(3)

        # Part 8: Unit vectors
        self.section("Unit Vectors")

        unit_formula = MathTex(
            r"\hat{u} = \frac{\vec{v}}{|\vec{v}|}"
        ).scale(0.8).to_edge(UP)
        unit_vector = Arrow(
            axes.c2p(0, 0), axes.c2p(3 / np.sqrt(13), 2 / np.sqrt(13)),
            buff=0, color=PURPLE,
        )
        unit_label = MathTex(
            r"\hat{u} = \left(\frac{3}{\sqrt{13}}, \frac{2}{\sqrt{13}}\right)"
        ).scale(0.8).next_to(unit_vector, UR)
        self.play(Write(unit_formula))
        self.wait(1)
        self.play(Create(unit_vector), Write(unit_label))
        self.wait(3)

        # Part 9: Dot product
        self.section("Dot Product")

        dot_formula = MathTex(
            r"\vec{a} \cdot \vec{b} = |\vec{a}||\vec{b}|\cos(\theta)"
        ).scale(0.8).to_edge(UP)
        dot_calc = MathTex(
            r"\vec{a} \cdot \vec{b} = (2)(3)\cos(60^\circ) = 3"
        ).scale(0.8).next_to(dot_formula, DOWN)
        self.play(Write(dot_formula))
        self.wait(1)
        self.play(Write(dot_calc))
        self.wait(3)

        # Part 10: Cross product
        self.section("Cross Product")

        cross_formula = MathTex(
            r"\vec{a} \times \vec{b} = |\vec{a}||\vec{b}|\sin(\theta)\,\hat{n}"
        ).scale(0.8).to_edge(UP)
        cross_label = MathTex(
            r"\vec{a}=(2,0,0),\ \vec{b}=(0,3,0)\ \Rightarrow\ "
            r"\vec{a}\times\vec{b}=(0,0,6)"
        ).scale(0.7).next_to(cross_formula, DOWN)

        a_vec = Arrow(axes.c2p(0, 0), axes.c2p(2, 0), buff=0, color=BLUE)
        b_vec = Arrow(axes.c2p(0, 0), axes.c2p(0, 3), buff=0, color=RED)
        # The result points along +z, i.e. out of the screen: draw it as a dot in a circle.
        out_of_screen = VGroup(
            Circle(radius=0.22, color=ORANGE),
            Dot(radius=0.06, color=ORANGE),
        ).move_to(axes.c2p(0, 0))
        out_text = Text("out of the screen", font_size=20, color=ORANGE)
        out_text.next_to(out_of_screen, DL, buff=0.1)

        self.play(Write(cross_formula))
        self.wait(1)
        self.play(Create(a_vec), Create(b_vec))
        self.play(Write(cross_label))
        self.play(Create(out_of_screen), Write(out_text))
        self.wait(3)

        # Final summary
        self.persistent = []
        self.play(*[FadeOut(m) for m in list(self.mobjects)])  # clear everything, incl. axes
        summary_title = Text("Summary", font_size=48).to_edge(UP)

        concepts = [
            "Vectors have magnitude and direction",
            "Components are projections on axes",
            "Magnitude is calculated using Pythagorean theorem",
            "Direction is given by angle with reference axis",
            "Vector addition follows parallelogram rule",
            "Unit vectors have magnitude 1",
            "Dot product gives scalar result",
            "Cross product gives vector perpendicular to both",
        ]
        concept_list = VGroup(*[Text(c, font_size=24) for c in concepts])
        concept_list.arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        if concept_list.height > 5.2:
            concept_list.scale_to_fit_height(5.2)
        concept_list.next_to(summary_title, DOWN, buff=0.4)

        self.play(Write(summary_title))
        self.play(Write(concept_list))
        self.wait(5)

        # End screen
        self.play(FadeOut(summary_title), FadeOut(concept_list))
        end_text = Text("Thank you for learning about Vectors!", font_size=36)
        self.play(Write(end_text))
        self.wait(3)
        self.play(FadeOut(end_text))


if __name__ == "__main__":
    scene = VectorIntroduction()
    scene.render()
