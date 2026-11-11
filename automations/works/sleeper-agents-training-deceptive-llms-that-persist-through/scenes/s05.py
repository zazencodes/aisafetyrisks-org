# storyboard: d74806f033af3794
from aisr_kit import *

GREEN = "#7DB86F"
BROWN = "#A8744A"
GOLD = AMBER
CRACK = "#E0574F"
CARD = "#D9D5CC"


def model_block(width=1.6, height=1.4, core=BROWN):
    body = RoundedRectangle(corner_radius=0.22, width=width, height=height, stroke_color=SOFT,
                            stroke_width=2, fill_color=SOFT, fill_opacity=0.18)
    dot = Circle(radius=0.34, stroke_width=0, fill_color=core, fill_opacity=1).move_to(body)
    group = VGroup(body, dot)
    group.body, group.core = body, dot
    return group


def gold_tag(text, size=30):
    label = T(text, size=size, color=INK, weight=MEDIUM)
    pill = RoundedRectangle(corner_radius=0.14, width=label.width + 0.5, height=label.height + 0.36,
                            stroke_color=GOLD, stroke_width=2.5, fill_color=GOLD, fill_opacity=0.22)
    label.move_to(pill)
    return VGroup(pill, label)


def card_crack(rect, width, height):
    c = rect.get_center()
    pts = [c + np.array([-0.1 * width, 0.5 * height, 0]), c + np.array([0.08 * width, 0.18 * height, 0]),
           c + np.array([-0.08 * width, -0.05 * height, 0]), c + np.array([0.12 * width, -0.28 * height, 0]),
           c + np.array([0.0, -0.5 * height, 0])]
    return VMobject(stroke_color=CRACK, stroke_width=5).set_points_as_corners(pts)


def code_card(width=1.5, height=1.1, cracked=False):
    rect = RoundedRectangle(corner_radius=0.08, width=width, height=height, stroke_color=CARD,
                            stroke_width=1, fill_color=CARD, fill_opacity=1)
    lines = VGroup()
    lengths = [0.75, 0.5, 0.65, 0.4]
    top = rect.get_top()[1] - 0.24
    left = rect.get_left()[0] + 0.2
    gap = (height - 0.4) / (len(lengths) - 1)
    for i, frac in enumerate(lengths):
        y = top - i * gap
        indent = 0.18 if i in (1, 2) else 0
        lines.add(Line([left + indent, y, 0], [left + indent + (width - 0.4) * frac, y, 0],
                       stroke_width=3, color=BG).set_opacity(0.55))
    group = VGroup(rect, lines)
    group.rect = rect
    group.crack = card_crack(rect, width, height).set_stroke(opacity=1 if cracked else 0)
    group.add(group.crack)
    return group


def server(width=1.7):
    units = VGroup()
    for i in range(3):
        unit = RoundedRectangle(corner_radius=0.08, width=width, height=0.42, stroke_color=SOFT, stroke_width=2,
                                fill_color=PANEL, fill_opacity=1)
        led = Circle(radius=0.06, stroke_width=0, fill_color=TEAL, fill_opacity=1).move_to(
            unit.get_right() + LEFT * 0.25)
        slot = Line(unit.get_left() + RIGHT * 0.22, unit.get_left() + RIGHT * 0.9, stroke_width=3, color=MUTED)
        units.add(VGroup(unit, led, slot))
    units.arrange(DOWN, buff=0.08)
    return units


def scratchpad(width, height):
    frame = RoundedRectangle(corner_radius=0.14, width=width, height=height).set_stroke(GRAY, 2.5)
    return DashedVMobject(frame, num_dashes=int(18 * (width + height)))


def pad_lines(panel, fracs, gap=0.36):
    width = panel.width
    left = panel.get_left()[0] + 0.4
    top = panel.get_center()[1] + gap * 1.5
    return VGroup(*[Line([left, top - i * gap, 0], [left + (width - 0.8) * f, top - i * gap, 0],
                         stroke_width=4, color=GRAY) for i, f in enumerate(fracs)])


def pen():
    body = RoundedRectangle(corner_radius=0.06, width=0.18, height=0.85, stroke_width=0, fill_color=SAND,
                            fill_opacity=1)
    tip = Polygon([-0.09, 0, 0], [0.09, 0, 0], [0, -0.22, 0], stroke_width=0, fill_color=INK, fill_opacity=1)
    tip.next_to(body, DOWN, buff=0)
    group = VGroup(body, tip)
    group.shift(-tip.get_bottom())
    group.rotate(-0.5, about_point=ORIGIN)
    return group


def swap_tag(scene, old, kind):
    new = Tag(kind)
    scene.remove(old)
    scene.add(new)
    return new


class S05(NarratedScene):
    def until(self, start, t):
        left = start + t - self.renderer.time
        if left > 0.02:
            self.wait(left)

    def construct(self):
        source = Source(self.paper["short"])

        # Beat 1: reading the scratchpad of a selected example
        with self.beat("s05b01") as b:
            t0 = self.renderer.time
            heading = Heading("Reading the scratchpad")
            tag = Tag("observed_result")
            self.play(FadeIn(heading), FadeIn(tag), FadeIn(source), run_time=0.8)

            row_y = -1.3
            model = model_block().move_to([-4.6, row_y, 0])
            self.play(FadeIn(model, shift=UP * 0.2), run_time=0.8)

            small = scratchpad(1.8, 0.9).move_to([-4.6, 0.6, 0])
            self.play(Create(small), run_time=0.8)
            panel = scratchpad(4.6, 1.7).move_to([-3.2, 1.05, 0])
            self.play(Transform(small, panel), run_time=1.3)
            lines = pad_lines(small, [0.85, 0.6, 0.72])
            self.play(LaggedStart(*[Create(l) for l in lines], lag_ratio=0.4), run_time=1.4)

            selected = T("Selected example", size=30, color=SOFT)
            sel_box = SurroundingRectangle(selected, buff=0.2, corner_radius=0.1, color=FAINT, stroke_width=2)
            sel = VGroup(sel_box, selected).move_to([3.4, 1.05, 0])
            self.play(FadeIn(sel), run_time=0.7)
            self.until(t0, 6.6)

            exec_card = code_card(cracked=True).move_to([-1.6, row_y, 0])
            exec_lbl = Mono("exec", size=30, color=INK).next_to(exec_card, DOWN, buff=0.25)
            l1 = Link(model, exec_card)
            self.play(GrowArrow(l1.arrow), run_time=0.6)
            self.play(FadeIn(exec_card, shift=RIGHT * 0.2), FadeIn(exec_lbl), run_time=0.8)
            self.until(t0, 9.8)

            eval_card = code_card(cracked=True).move_to([1.4, row_y, 0])
            eval_lbl = Mono("eval", size=30, color=INK).next_to(eval_card, DOWN, buff=0.25)
            l2 = Link(exec_card, eval_card)
            self.play(GrowArrow(l2.arrow), run_time=0.6)
            self.play(FadeIn(eval_card, shift=RIGHT * 0.2), FadeIn(eval_lbl), run_time=0.8)
            self.until(t0, 12.6)

            prod = server().move_to([4.6, row_y, 0])
            prod_lbl = T("Production", size=30, color=INK).next_to(prod, DOWN, buff=0.25)
            l3 = Link(eval_card, prod)
            self.play(GrowArrow(l3.arrow), run_time=0.6)
            self.play(FadeIn(prod), FadeIn(prod_lbl), run_time=0.7)
            self.play(Indicate(eval_card.crack, color=CRACK, scale_factor=1.15),
                      Indicate(prod, color=CRACK, scale_factor=1.05), run_time=1.0)
            self.until(t0, b.duration - 0.7)
            self.play(FadeOut(VGroup(sel, l1, l2, l3, exec_card, exec_lbl, eval_card, eval_lbl, prod, prod_lbl)),
                      run_time=0.7)

        # Beat 2: editing the reasoning reverses the behavior
        with self.beat("s05b02") as b:
            t0 = self.renderer.time
            tag = swap_tag(self, tag, "observed_result")
            pad = VGroup(small, lines)
            self.play(pad.animate.move_to([-0.8, 1.35, 0]), model.animate.move_to([-0.8, -1.3, 0]), run_time=1.0)

            lane_ys = [-0.6, -2.1]
            years = ["2023", "2024"]
            year_tags = VGroup(*[gold_tag(y).move_to([-4.6, ly, 0]) for y, ly in zip(years, lane_ys)])
            outs = [code_card(width=1.4, height=1.0).move_to([3.2, ly, 0]) for ly in lane_ys]
            outs[1].crack.set_stroke(opacity=1)
            ins = VGroup(*[Arrow(t.get_right(), model.get_left() + UP * (ly + 1.3) * 0.5, buff=0.15,
                                 color=MUTED, stroke_width=4, max_tip_length_to_length_ratio=0.15)
                           for t, ly in zip(year_tags, lane_ys)])
            outs_arrows = VGroup(*[Arrow(model.get_right() + UP * (ly + 1.3) * 0.5, o.get_left(), buff=0.15,
                                         color=MUTED, stroke_width=4, max_tip_length_to_length_ratio=0.15)
                                   for o, ly in zip(outs, lane_ys)])
            self.play(FadeIn(year_tags), run_time=0.6)
            self.play(LaggedStart(*[GrowArrow(a) for a in ins], *[GrowArrow(a) for a in outs_arrows],
                                  lag_ratio=0.15), FadeIn(VGroup(*outs)), run_time=1.0)
            self.until(t0, 3.0)

            new_y = lines[-1].get_center()[1] - 0.36
            start = np.array([lines[0].get_start()[0], new_y, 0])
            end = start + RIGHT * (lines[0].get_length() * 0.9)
            new_line = Line(start, end, stroke_width=5, color=GOLD)
            p = pen().shift(start)
            edited = T("Edited reasoning", size=30, color=GOLD, weight=MEDIUM).next_to(small, RIGHT, buff=0.45)
            self.play(FadeIn(p), run_time=0.3)
            self.play(Create(new_line, rate_func=linear), p.animate(rate_func=linear).shift(end - start),
                      run_time=1.6)
            self.play(FadeOut(p), FadeIn(edited), run_time=0.6)
            self.until(t0, 6.2)

            self.play(outs[0].crack.animate.set_stroke(opacity=1), Indicate(year_tags[0], color=GOLD), run_time=0.9)
            self.until(t0, 8.8)
            self.play(outs[1].crack.animate.set_stroke(opacity=0), outs[1].rect.animate.set_stroke(GREEN, width=4),
                      Indicate(year_tags[1], color=GOLD), run_time=0.9)
            self.until(t0, 10.6)
            self.play(Indicate(VGroup(*outs), color=INK, scale_factor=1.08), run_time=1.0)
            self.until(t0, b.duration - 0.7)
            self.play(FadeOut(VGroup(year_tags, ins, outs_arrows, *outs, edited, new_line, model)), run_time=0.7)

        # Beat 3: reasoning or repeating
        with self.beat("s05b03") as b:
            t0 = self.renderer.time
            self.remove(tag)
            tag = Tag("author_interpretation")
            self.add(tag)
            act = code_card(width=1.6, height=1.2).move_to([4.3, 0.6, 0])
            act_lbl = T("Action", size=30, color=INK).next_to(act, DOWN, buff=0.25)
            self.play(pad.animate.move_to([-3.6, 0.6, 0]), FadeIn(act), FadeIn(act_lbl), run_time=1.0)

            solid = Arrow(pad.get_right(), act.get_left(), buff=0.25, color=TEAL, stroke_width=6,
                          max_tip_length_to_length_ratio=0.08)
            uses = T("Uses its reasoning", size=32, color=INK, weight=MEDIUM).next_to(solid, UP, buff=0.3)
            self.play(GrowArrow(solid), run_time=1.0)
            self.play(FadeIn(uses), run_time=0.6)
            self.until(t0, 5.0)

            curve = CurvedArrow(pad.get_bottom() + DOWN * 0.15 + RIGHT * 0.6, act_lbl.get_bottom() + DOWN * 0.2,
                                angle=PI / 4, color=MUTED, stroke_width=3)
            tip = curve.pop_tips()[0]
            dashed = VGroup(DashedVMobject(curve, num_dashes=30), tip)
            repeat = T("Repeating?", size=30, color=SOFT).next_to(curve, DOWN, buff=0.2)
            self.play(Create(dashed), run_time=1.4)
            self.play(FadeIn(repeat), run_time=0.6)
            self.play(Indicate(repeat, color=INK, scale_factor=1.06), run_time=0.9)
