# -*- coding: utf-8 -*-
"""
ضرب خارجی (برداری) — آموزش گام‌به‌گام

صحنه‌ها:
    CrossProductDeterminant   روش دترمینان: در هر مرحله سطر و ستون مزاحم خط می‌خورند
    CrossProductExpansion     روش ضرب عادی: باز کردن پرانتزها و قاعده‌ی î→ĵ→k̂
    CrossProductGeometry      معنای هندسی: عمود بودن، جهت، مساحت متوازی‌الاضلاع

اجرا:
    manim -pql cross_product.py CrossProductDeterminant
    manim -qh  cross_product.py CrossProductDeterminant CrossProductExpansion CrossProductGeometry

مثال عددی در هر دو روش یکی است:  A = (2, 1, 3) ،  B = (1, 4, 2)  ⟹  A × B = (−10, −1, 7)
"""

from manim import *
import numpy as np

FA_FONT = "Vazirmatn"
config.background_color = "#111827"

C_A = BLUE_C
C_B = GREEN_C
C_UNIT = [ORANGE, TEAL_C, PINK]  # رنگ î ، ĵ ، k̂
UNIT = [r"\hat i", r"\hat j", r"\hat k"]
XYZ = ["x", "y", "z"]


# ----------------------------------------------------------------- ابزارها
def fa(text, size=30, color=WHITE, bold=False):
    """متن فارسی راست‌به‌چپ (MarkupText؛ Text بعضی رشته‌های فارسی را خراب می‌کند)."""
    safe = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return MarkupText(
        safe, font=FA_FONT, font_size=size, color=color, weight=BOLD if bold else NORMAL
    )


def title_bar(text):
    t = fa(text, 36, YELLOW, bold=True).to_edge(UP, buff=0.3)
    line = Line(LEFT, RIGHT, color=YELLOW, stroke_width=2)
    line.set_width(t.width + 0.6).next_to(t, DOWN, buff=0.1)
    return VGroup(t, line)


class Narrated(Scene):
    """صحنه‌ای با زیرنویس فارسی پایین صفحه."""

    _sub = None

    def say(self, text, color=GREY_A, run_time=0.6):
        new = fa(text, 28, color).to_edge(DOWN, buff=0.3)
        if self._sub is None:
            self.play(FadeIn(new, shift=UP * 0.2), run_time=run_time)
        else:
            self.play(
                FadeOut(self._sub, shift=UP * 0.2),
                FadeIn(new, shift=UP * 0.2),
                run_time=run_time,
            )
        self._sub = new


def slash(mob, color=RED_C, pad=0.08):
    """خط مورب روی یک عنصر (خط‌خوردن)."""
    return Line(
        mob.get_corner(DL) + (DL * pad),
        mob.get_corner(UR) + (UR * pad),
        color=color,
        stroke_width=6,
    )


# ============================================================ ۱. دترمینان
# مشخصات سه مؤلفه: ستونی که حذف نمی‌شود، علامت و دو قطر ۲×۲ (سطر، ستون)
COMPS = [
    dict(col=0, sign="", lbl="+", main=((1, 1), (2, 2)), anti=((1, 2), (2, 1))),
    dict(col=1, sign="-", lbl="-", main=((1, 0), (2, 2)), anti=((1, 2), (2, 0))),
    dict(col=2, sign="+", lbl="+", main=((1, 0), (2, 1)), anti=((1, 1), (2, 0))),
]
SYM = [UNIT, ["A_x", "A_y", "A_z"], ["B_x", "B_y", "B_z"]]
NUM = [UNIT, ["2", "1", "3"], ["1", "4", "2"]]


def cell_color(r, c):
    return C_UNIT[c] if r == 0 else (C_A if r == 1 else C_B)


class CrossProductDeterminant(Narrated):
    H, V, FS = 1.3, 0.95, 44
    EXPR_X = -1.55
    LINE_Y = [1.35, 0.25, -0.85]

    def construct(self):
        self.add(title_bar("ضرب خارجی به روش دترمینان"))
        vecs = MathTex(
            r"\vec A=(A_x,A_y,A_z)", r",\quad", r"\vec B=(B_x,B_y,B_z)", font_size=34
        )
        vecs[0].set_color(C_A)
        vecs[2].set_color(C_B)
        vecs.move_to(UP * 2.55)
        self.play(Write(vecs))

        # --- ماتریس سه در سه
        self.cells = [
            [
                MathTex(SYM[r][c], font_size=self.FS, color=cell_color(r, c)).move_to(
                    [(c - 1) * self.H, (1 - r) * self.V, 0]
                )
                for c in range(3)
            ]
            for r in range(3)
        ]
        grid = VGroup(*[x for row in self.cells for x in row])
        bw, bh = self.H + 0.7, self.V + 0.65
        bars = VGroup(
            Line([-bw, -bh, 0], [-bw, bh, 0]), Line([bw, -bh, 0], [bw, bh, 0])
        )
        det = VGroup(grid, bars)
        det.move_to(LEFT * 4.1 + UP * 0.15)
        self.sign_lbls = VGroup(
            *[
                MathTex(s, font_size=34, color=GREY_B).move_to(
                    self.cells[0][c].get_center() + UP * 1.0
                )
                for c, s in enumerate(["+", "-", "+"])
            ]
        )
        self.say("بردار اول را در سطر دوم و بردار دوم را در سطر سوم می‌نویسیم")
        self.play(
            Create(bars), LaggedStart(*[Write(x) for x in grid[3:]], lag_ratio=0.15)
        )
        self.say("در سطر اول بردارهای یکه‌ی î ، ĵ ، k̂ قرار می‌گیرند")
        self.play(LaggedStart(*[Write(x) for x in grid[:3]], lag_ratio=0.3))
        self.say("بالای هر ستون یک علامت داریم: ‹+ − +›  (شطرنجی)")
        self.play(FadeIn(self.sign_lbls, shift=DOWN * 0.2))
        self.wait(0.5)

        # --- ساخت خط‌های نتیجه (مخفی تا لحظه‌ی استفاده)
        self.lines = []
        for k in range(3):
            self.lines.append(self.expr_line(k))

        # expr_line() returns a dictionary; its complete MathTex group is ["group"].
        prefix = MathTex(r"\vec A\times\vec B=", font_size=40)
        prefix.next_to(self.lines[0]["group"], LEFT, buff=0.15)
        self.play(Write(prefix))


        for k in range(3):
            self.run_component(k)

        # --- جمع‌بندی نمادین
        self.say("سه مؤلفه کنار هم، همان ضرب خارجی را می‌سازند", YELLOW)
        allbox = SurroundingRectangle(
            VGroup(prefix, *[l["group"] for l in self.lines]),
            color=YELLOW,
            buff=0.2,
            corner_radius=0.12,
        )
        self.play(Create(allbox))
        self.wait(1.5)

        # --- جایگذاری عدد
        self.say("حالا مقدارها را می‌گذاریم:  A = (۲، ۱، ۳)  و  B = (۱، ۴، ۲)")
        newvecs = MathTex(r"\vec A=(2,1,3)", r",\quad", r"\vec B=(1,4,2)", font_size=34)
        newvecs[0].set_color(C_A)
        newvecs[2].set_color(C_B)
        newvecs.move_to(vecs)
        newcells = [
            [
                MathTex(NUM[r][c], font_size=self.FS, color=cell_color(r, c)).move_to(
                    self.cells[r][c]
                )
                for c in range(3)
            ]
            for r in range(3)
        ]
        self.play(
            ReplacementTransform(vecs, newvecs),
            *[
                ReplacementTransform(self.cells[r][c], newcells[r][c])
                for r in (1, 2)
                for c in range(3)
            ],
        )
        self.cells = newcells
        self.wait(0.5)

        old = VGroup(prefix, *[l["group"] for l in self.lines], allbox)
        n_lines = [
            MathTex(r"\vec A\times\vec B=\hat i\,(1\times2-3\times4)", font_size=38),
            MathTex(r"-\,\hat j\,(2\times2-3\times1)", font_size=38),
            MathTex(r"+\,\hat k\,(2\times4-1\times1)", font_size=38),
        ]
        n_lines[0].move_to([self.EXPR_X + 3.5, self.LINE_Y[0], 0])
        n_lines[1].next_to(n_lines[0], DOWN, buff=0.35, aligned_edge=LEFT).shift(
            RIGHT * 1.78
        )
        n_lines[2].next_to(n_lines[1], DOWN, buff=0.35, aligned_edge=LEFT)
        for a, b in zip(n_lines[1:], n_lines[:2]):
            pass
        self.play(ReplacementTransform(old, VGroup(*n_lines)))
        self.say("هر پرانتز را حساب می‌کنیم")
        e_lines = [
            MathTex(r"\vec A\times\vec B=\hat i\,(2-12)", font_size=38),
            MathTex(r"-\,\hat j\,(4-3)", font_size=38),
            MathTex(r"+\,\hat k\,(8-1)", font_size=38),
        ]
        r_lines = [
            MathTex(r"\vec A\times\vec B=-10\,\hat i", font_size=38),
            MathTex(r"-\,1\,\hat j", font_size=38),
            MathTex(r"+\,7\,\hat k", font_size=38),
        ]
        for stage in (e_lines, r_lines):
            for tgt, src in zip(stage, n_lines):
                tgt.move_to(src, aligned_edge=LEFT)
            self.play(*[TransformMatchingTex(s, t) for s, t in zip(n_lines, stage)])
            n_lines = stage
            self.wait(0.8)
        final = MathTex(
            r"\vec A\times\vec B=(-10,\,-1,\,7)", font_size=48, color=YELLOW
        )
        final.move_to(RIGHT * 2.2 + DOWN * 2.3)
        self.say("نتیجه: برداری با مؤلفه‌های (−۱۰ ، −۱ ، ۷)", YELLOW)
        self.play(
            Write(final), Create(SurroundingRectangle(final, color=YELLOW, buff=0.2))
        )
        self.wait(3)

    # ---------------------------------------------------------------
    def expr_line(self, k):
        """خط k از نتیجه: [علامت] واحد ( حاصل‌ضرب‌ − حاصل‌ضرب )  — هنوز روی صحنه نیست."""
        spec = COMPS[k]
        (a1, a2), (b1, b2) = spec["main"], spec["anti"]
        mk = lambda rc: MathTex(SYM[rc[0]][rc[1]], font_size=40, color=cell_color(*rc))
        pieces = dict(
            sign=MathTex(spec["sign"], font_size=40) if spec["sign"] else None,
            unit=MathTex(UNIT[k], font_size=40, color=C_UNIT[k]),
            lp=MathTex("(", font_size=40),
            p1=[mk(a1), mk(a2)],
            minus=MathTex("-", font_size=40, color=RED_C),
            p2=[mk(b1), mk(b2)],
            rp=MathTex(")", font_size=40),
        )
        pr1 = VGroup(*pieces["p1"]).arrange(RIGHT, buff=0.05)
        pr2 = VGroup(*pieces["p2"]).arrange(RIGHT, buff=0.05)
        seq = [pieces["sign"]] if pieces["sign"] else []
        seq += [pieces["unit"], pieces["lp"], pr1, pieces["minus"], pr2, pieces["rp"]]
        group = VGroup(*seq).arrange(RIGHT, buff=0.12)
        x0 = (
            self.EXPR_X + 1.75
            if k == 0
            else self.EXPR_X + 1.75 - (0.45 if spec["sign"] else 0)
        )
        group.move_to([x0, self.LINE_Y[k], 0], aligned_edge=LEFT)
        pieces["group"] = group
        return pieces

    def run_component(self, k):
        spec, P = COMPS[k], self.lines[k]
        col = spec["col"]
        cells = self.cells
        hdr = cells[0][col]
        names = ["î", "ĵ", "k̂"]

        # ۱) نشان دادن عنصر مورد نظر و علامتش
        self.say(f"مؤلفه‌ی {names[k]}: روی {names[k]} تمرکز می‌کنیم", C_UNIT[k])
        rect = SurroundingRectangle(hdr, color=C_UNIT[k], buff=0.15, corner_radius=0.1)
        self.play(
            Create(rect),
            Indicate(hdr, scale_factor=1.4),
            Indicate(self.sign_lbls[col], color=YELLOW, scale_factor=1.6),
        )

        # ۲) خط‌زدن عنصرهای مزاحم: بقیه‌ی سطر اول و بقیه‌ی ستون همان واحد
        removed = [cells[0][c] for c in range(3) if c != col] + [
            cells[r][col] for r in (1, 2)
        ]
        self.say(f"سطر و ستونِ {names[k]} را کنار می‌گذاریم: این عنصرها مزاحم‌اند", RED_C)
        strikes = VGroup(*[slash(m) for m in removed])
        self.play(
            LaggedStart(*[Create(s) for s in strikes], lag_ratio=0.2),
            *[m.animate.set_opacity(0.2) for m in removed],
            run_time=1.6,
        )
        self.wait(0.4)

        # ۳) چهار عنصر باقی‌مانده = یک دترمینان ۲×۲
        keep = [cells[r][c] for r in (1, 2) for c in range(3) if c != col]
        boxes = VGroup(
            *[
                SurroundingRectangle(m, color=YELLOW, buff=0.12, corner_radius=0.08)
                for m in keep
            ]
        )
        self.say("چهار عنصر باقی‌مانده یک دترمینان ۲×۲ می‌سازند")
        self.play(LaggedStart(*[Create(b) for b in boxes], lag_ratio=0.15))
        self.play(*[Indicate(m, scale_factor=1.25) for m in keep])

        # ۴) ضرب ضربدری: قطر اصلی (+) و قطر فرعی (−)
        (m1, m2), (n1, n2) = spec["main"], spec["anti"]
        arr_main = Arrow(
            cells[m1[0]][m1[1]].get_center(),
            cells[m2[0]][m2[1]].get_center(),
            buff=0.38,
            color=GREEN_C,
            stroke_width=5,
            tip_length=0.2,
        )
        arr_anti = Arrow(
            cells[n1[0]][n1[1]].get_center(),
            cells[n2[0]][n2[1]].get_center(),
            buff=0.38,
            color=RED_C,
            stroke_width=5,
            tip_length=0.2,
        )
        self.say("ضرب ضربدری: قطر اصلی با علامت + ، قطر فرعی با علامت −", GREEN_C)
        self.play(GrowArrow(arr_main))
        self.play(GrowArrow(arr_anti))

        # ۵) ساختن عبارت: هر عنصر از ماتریس به جای خودش در فرمول می‌پرد
        self.say(
            f"عنصرها را به فرمول منتقل می‌کنیم:  {names[k]} × (قطر اصلی − قطر فرعی)"
        )
        if P["sign"] is not None:
            self.play(Write(P["sign"]))
        self.play(TransformFromCopy(hdr, P["unit"]), Write(P["lp"]))
        self.play(
            *[
                TransformFromCopy(cells[m1[0]][m1[1]], P["p1"][0]),
                TransformFromCopy(cells[m2[0]][m2[1]], P["p1"][1]),
            ]
        )
        self.play(Write(P["minus"]))
        self.play(
            *[
                TransformFromCopy(cells[n1[0]][n1[1]], P["p2"][0]),
                TransformFromCopy(cells[n2[0]][n2[1]], P["p2"][1]),
            ]
        )
        self.play(Write(P["rp"]))
        self.wait(0.6)

        # ۶) پاک‌سازی برای مرحله‌ی بعد
        self.play(
            FadeOut(VGroup(rect, strikes, boxes, arr_main, arr_anti)),
            *[m.animate.set_opacity(1) for m in removed],
        )


# ====================================================== ۲. روش ضرب عادی
class CrossProductExpansion(Narrated):
    def construct(self):
        self.add(title_bar("ضرب خارجی به روش ضرب عادی (باز کردن پرانتز)"))
        A = MathTex(
            r"\vec A=",
            "A_x",
            r"\hat i+",
            "A_y",
            r"\hat j+",
            "A_z",
            r"\hat k",
            font_size=34,
        )
        B = MathTex(
            r"\vec B=",
            "B_x",
            r"\hat i+",
            "B_y",
            r"\hat j+",
            "B_z",
            r"\hat k",
            font_size=34,
        )
        for m, col in ((A, C_A), (B, C_B)):
            m.set_color(col)
            for j, uc in zip((2, 4, 6), C_UNIT):
                m[j].set_color(uc)
        VGroup(A, B).arrange(DOWN, aligned_edge=LEFT, buff=0.25).to_corner(UL).shift(
            DOWN * 0.95 + RIGHT * 0.3
        )
        self.say("هر بردار را به صورت مجموع مؤلفه‌هایش می‌نویسیم")
        self.play(Write(A), Write(B))

        # --- ۹ جمله
        hs, vs = 2.8, 1.0
        center = np.array([-2.7, -0.55, 0])
        terms = [[None] * 3 for _ in range(3)]
        for r in range(3):
            for c in range(3):
                t = MathTex(
                    f"A_{XYZ[r]}",
                    f"B_{XYZ[c]}",
                    rf"\,({UNIT[r]}\times{UNIT[c]})",
                    font_size=32,
                )
                t[0].set_color(C_A)
                t[1].set_color(C_B)
                t.move_to(center + np.array([(c - 1) * hs, (1 - r) * vs, 0]))
                terms[r][c] = t
        self.say("هر جمله‌ی A را در هر جمله‌ی B ضرب می‌کنیم: ۳×۳ = ۹ جمله")
        self.play(
            LaggedStart(
                *[Write(terms[r][c]) for r in range(3) for c in range(3)],
                lag_ratio=0.12,
            )
        )
        self.wait(0.5)

        # --- ۳ جمله‌ی صفر
        self.say("ضرب هر بردار یکه در خودش صفر است:  î×î = ĵ×ĵ = k̂×k̂ = 0", RED_C)
        diag = [terms[i][i] for i in range(3)]
        self.play(*[Indicate(d, color=RED_C) for d in diag])
        strikes = VGroup(*[slash(d, pad=0.1) for d in diag])
        self.play(LaggedStart(*[Create(s) for s in strikes], lag_ratio=0.3))
        zeros = [MathTex("0", font_size=32, color=GREY_B).move_to(d) for d in diag]
        self.play(
            *[ReplacementTransform(d, z) for d, z in zip(diag, zeros)], FadeOut(strikes)
        )
        self.play(*[FadeOut(z, scale=0.3) for z in zeros])

        # --- قاعده‌ی دوری
        node_pos = [
            np.array([4.6, 1.7, 0]),
            np.array([5.9, -0.55, 0]),
            np.array([3.3, -0.55, 0]),
        ]
        nodes = VGroup(
            *[
                MathTex(UNIT[i], font_size=44, color=C_UNIT[i]).move_to(node_pos[i])
                for i in range(3)
            ]
        )
        arrows = VGroup(
            *[
                Arrow(
                    node_pos[i],
                    node_pos[(i + 1) % 3],
                    buff=0.55,
                    color=GREY_A,
                    stroke_width=4,
                )
                for i in range(3)
            ]
        )
        rule = (
            VGroup(
                fa("هم‌جهت با فلش‌ها ⟸ علامت +", 24, GREEN_C),
                fa("خلاف فلش‌ها ⟸ علامت −", 24, RED_C),
            )
            .arrange(DOWN)
            .move_to([4.6, -2.0, 0])
        )
        self.say(
            "قاعده‌ی دوری:  î ← ĵ ← k̂ ← î  ؛ ضرب دو بردار یکه برابر بردار یکه‌ی سوم است"
        )
        self.play(FadeIn(nodes), Create(arrows), FadeIn(rule))

        # --- جمله‌ها را با قاعده حل می‌کنیم
        results = {}
        pos_cells = [(0, 1), (1, 2), (2, 0)]
        neg_cells = [(1, 0), (2, 1), (0, 2)]
        for group, sign, color, msg in (
            (pos_cells, "+", GREEN_C, "هم‌جهت با فلش‌ها ⟸ مثبت"),
            (neg_cells, "-", RED_C, "خلاف جهت فلش‌ها ⟸ منفی"),
        ):
            self.say(msg, color)
            for r, c in group:
                third = 3 - r - c
                t = terms[r][c]
                box = SurroundingRectangle(t, color=color, buff=0.1, corner_radius=0.08)
                idx = r if sign == "+" else c  # فلش مربوط به این جفت
                self.play(
                    Create(box),
                    Indicate(arrows[idx], color=color, scale_factor=1.15),
                    run_time=0.8,
                )
                res = MathTex(sign, f"A_{XYZ[r]}B_{XYZ[c]}", UNIT[third], font_size=36)
                res[0].set_color(color)
                res[1].set_color(WHITE)
                res[2].set_color(C_UNIT[third])
                res.move_to(t)
                self.play(ReplacementTransform(t, res), FadeOut(box), run_time=0.8)
                results[(r, c)] = res

        # --- دسته‌بندی بر حسب î ، ĵ ، k̂
        self.say("جمله‌های هم‌نوع (با یک بردار یکه) را کنار هم جمع می‌کنیم", YELLOW)
        groups = {0: [(1, 2), (2, 1)], 1: [(2, 0), (0, 2)], 2: [(0, 1), (1, 0)]}
        ys = [0.55, -0.45, -1.45]
        for u, cs in groups.items():
            a, b = results[cs[0]], results[cs[1]]
            self.play(
                a.animate.move_to([-4.3, ys[u], 0]),
                b.animate.move_to([-1.7, ys[u], 0]),
                run_time=1,
            )
        fac = [
            MathTex(r"(A_yB_z-A_zB_y)\,\hat i", font_size=36),
            MathTex(r"(A_zB_x-A_xB_z)\,\hat j", font_size=36),
            MathTex(r"(A_xB_y-A_yB_x)\,\hat k", font_size=36),
        ]
        for u, f in enumerate(fac):
            f.set_color_by_tex(UNIT[u], C_UNIT[u])
            f[0][-2:].set_color(C_UNIT[u])
            f.move_to([-3.0, ys[u], 0])
        self.play(
            *[
                ReplacementTransform(VGroup(results[cs[0]], results[cs[1]]), fac[u])
                for u, cs in groups.items()
            ]
        )
        self.wait(0.8)

        final = MathTex(
            r"\begin{aligned}\vec A\times\vec B={}&(A_yB_z-A_zB_y)\,\hat i\\&+(A_zB_x-A_xB_z)\,\hat j\\&+(A_xB_y-A_yB_x)\,\hat k\end{aligned}",
            font_size=34,
        ).move_to([-3.0, -0.45, 0])
        self.say("همان فرمول روش دترمینان به دست آمد!", YELLOW)
        self.play(ReplacementTransform(VGroup(*fac), final))
        self.play(
            Create(
                SurroundingRectangle(final, color=YELLOW, buff=0.2, corner_radius=0.12)
            )
        )
        self.wait(1.5)

        # --- مثال عددی
        self.play(FadeOut(nodes), FadeOut(arrows), FadeOut(rule))
        self.say("با A = (۲، ۱، ۳) و B = (۱، ۴، ۲)")
        num = (
            VGroup(
                MathTex(r"\hat i:\; (1)(2)-(3)(4)=-10", font_size=36, color=C_UNIT[0]),
                MathTex(r"\hat j:\; (3)(1)-(2)(2)=-1", font_size=36, color=C_UNIT[1]),
                MathTex(r"\hat k:\; (2)(4)-(1)(1)=7", font_size=36, color=C_UNIT[2]),
            )
            .arrange(DOWN, aligned_edge=LEFT, buff=0.35)
            .move_to([4.3, 0.4, 0])
        )
        self.play(LaggedStart(*[Write(n) for n in num], lag_ratio=0.5))
        res = MathTex(
            r"\vec A\times\vec B=(-10,\,-1,\,7)", font_size=40, color=YELLOW
        ).next_to(num, DOWN, buff=0.5)
        self.play(Write(res))
        self.say("هر دو روش جواب یکسان می‌دهند", YELLOW)
        self.wait(3)


# ====================================================== ۳. معنای هندسی
class CrossProductGeometry(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=62 * DEGREES, theta=-60 * DEGREES, zoom=1.0)
        ax = ThreeDAxes(
            x_range=[0, 4],
            y_range=[0, 4],
            z_range=[0, 4],
            x_length=4,
            y_length=4,
            z_length=4,
        )
        title = title_bar("معنای هندسی ضرب خارجی")
        self.add_fixed_in_frame_mobjects(title)
        self.play(Create(ax))

        O = ax.c2p(0, 0, 0)
        A, B, C = ax.c2p(2, 0, 0), ax.c2p(1, 2, 0), ax.c2p(0, 0, 4)
        a_arr = Arrow3D(O, A, color=C_A)
        b_arr = Arrow3D(O, B, color=C_B)
        para = Polygon(
            O, A, A + (B - O), B, color=ORANGE, fill_color=ORANGE, fill_opacity=0.35
        )
        la = MathTex(r"\vec A", color=C_A).move_to(A + DOWN * 0.3 + RIGHT * 0.3)
        lb = MathTex(r"\vec B", color=C_B).move_to(B + RIGHT * 0.4)
        self.add_fixed_orientation_mobjects(la, lb)
        self.play(Create(a_arr), FadeIn(la))
        self.play(Create(b_arr), FadeIn(lb))

        t1 = fa("A و B یک صفحه می‌سازند", 26, ORANGE).to_corner(UL).shift(DOWN * 1.1)
        self.add_fixed_in_frame_mobjects(t1)
        self.play(FadeIn(para), FadeIn(t1))
        self.begin_ambient_camera_rotation(rate=0.12)
        self.wait(2)

        c_arr = Arrow3D(O, C, color=YELLOW)
        lc = MathTex(r"\vec A\times\vec B", color=YELLOW).move_to(
            C + UP * 0.4 + RIGHT * 0.5
        )
        self.add_fixed_orientation_mobjects(lc)
        t2 = VGroup(
            fa("جهت: عمود بر صفحه (قاعده‌ی دست راست)", 26, YELLOW),
            fa("چهار انگشت از A به B ← شست جهت A×B", 24, GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT)
        t2.next_to(t1, DOWN, aligned_edge=LEFT, buff=0.3)
        self.add_fixed_in_frame_mobjects(t2)
        self.play(Create(c_arr), FadeIn(lc), FadeIn(t2))
        self.wait(2)

        t3 = fa("اندازه = مساحت متوازی‌الاضلاع", 26, ORANGE)
        f3 = MathTex(
            r"|\vec A\times\vec B|=|\vec A||\vec B|\sin\theta=2\cdot\sqrt5\cdot\tfrac{2}{\sqrt5}=4",
            font_size=34,
        )
        t3f = VGroup(t3, f3).arrange(DOWN).to_edge(DOWN, buff=0.3)
        self.add_fixed_in_frame_mobjects(t3f)
        self.play(FadeIn(t3f, shift=UP * 0.2))
        self.wait(6)
        self.stop_ambient_camera_rotation()
