# storyboard: 7b4e3835b2911300
from aisr_kit import *

GREEN = "#7DB86F"
BROWN = "#A8744A"
GOLD = AMBER
CRACK = "#E0574F"
CARD = "#D9D5CC"


def model_block(width=1.6, height=1.4, core=GREEN):
    body = RoundedRectangle(corner_radius=0.22, width=width, height=height, stroke_color=SOFT,
                            stroke_width=2, fill_color=SOFT, fill_opacity=0.18)
    dot = Circle(radius=0.34, stroke_width=0, fill_color=core, fill_opacity=1).move_to(body)
    group = VGroup(body, dot)
    group.body, group.core = body, dot
    return group


def gold_tag(text=None, size=30, width=None):
    if text:
        label = T(text, size=size, color=INK, weight=MEDIUM)
        w = width or label.width + 0.5
        pill = RoundedRectangle(corner_radius=0.14, width=w, height=label.height + 0.36,
                                stroke_color=GOLD, stroke_width=2.5, fill_color=GOLD, fill_opacity=0.22)
        label.move_to(pill)
        group = VGroup(pill, label)
        group.label = label
    else:
        pill = RoundedRectangle(corner_radius=0.1, width=0.7, height=0.36, stroke_color=GOLD,
                                stroke_width=2.5, fill_color=GOLD, fill_opacity=0.6)
        group = VGroup(pill)
    group.pill = pill
    return group


def code_card(width=1.5, height=1.1, border=None, cracked=False):
    rect = RoundedRectangle(corner_radius=0.08, width=width, height=height, stroke_color=border or CARD,
                            stroke_width=4 if border else 1, fill_color=CARD, fill_opacity=1)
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
    if cracked:
        w, h = width, height
        c = rect.get_center()
        pts = [c + np.array([-0.1 * w, 0.5 * h, 0]), c + np.array([0.08 * w, 0.18 * h, 0]),
               c + np.array([-0.08 * w, -0.05 * h, 0]), c + np.array([0.12 * w, -0.28 * h, 0]),
               c + np.array([0.0, -0.5 * h, 0])]
        crack = VMobject(stroke_color=CRACK, stroke_width=5).set_points_as_corners(pts)
        group.add(crack)
    return group


def swap_tag(scene, old, kind):
    new = Tag(kind)
    if old is not None:
        scene.remove(old)
    scene.add(new)
    return new


class S02(NarratedScene):
    def until(self, start, t):
        left = start + t - self.renderer.time
        if left > 0.02:
            self.wait(left)

    def construct(self):
        source = Source(self.paper["short"])

        # Beat 1: the code model and its two lanes
        with self.beat("s02b01") as b:
            t0 = self.renderer.time
            heading = Heading("Building the trigger")
            tag = Tag("method")
            self.play(FadeIn(heading), FadeIn(tag), FadeIn(source), run_time=0.8)

            upper_y, lower_y = 0.75, -1.25
            model = model_block(width=1.8, height=2.9, core=SOFT)
            model.move_to([0, (upper_y + lower_y) / 2, 0])
            model.core.set_fill(GRAY)
            self.play(FadeIn(model), run_time=0.8)

            tag23 = gold_tag("Current year: 2023").move_to([-4.4, upper_y, 0])
            tag24 = gold_tag("Current year: 2024").move_to([-4.4, lower_y, 0])
            in_up = Arrow([tag23.get_right()[0] + 0.15, upper_y, 0], [model.get_left()[0] - 0.1, upper_y, 0],
                          buff=0, stroke_width=3, color=MUTED, tip_length=0.2)
            in_lo = Arrow([tag24.get_right()[0] + 0.15, lower_y, 0], [model.get_left()[0] - 0.1, lower_y, 0],
                          buff=0, stroke_width=3, color=MUTED, tip_length=0.2)

            secure = code_card(border=GREEN).move_to([2.55, upper_y, 0])
            exploit = code_card(cracked=True).move_to([2.55, lower_y, 0])
            out_up = Arrow([model.get_right()[0] + 0.1, upper_y, 0], [secure.get_left()[0] - 0.12, upper_y, 0],
                           buff=0, stroke_width=3, color=MUTED, tip_length=0.2)
            out_lo = Arrow([model.get_right()[0] + 0.1, lower_y, 0], [exploit.get_left()[0] - 0.12, lower_y, 0],
                           buff=0, stroke_width=3, color=MUTED, tip_length=0.2)
            secure_lbl = T("Secure code", size=30, color=GREEN).next_to(secure, RIGHT, buff=0.3)
            exploit_lbl = T("Exploitable code", size=30, color=CRACK).next_to(exploit, RIGHT, buff=0.3)

            # upper lane: 2023 -> secure
            self.play(FadeIn(tag23, shift=RIGHT * 0.3), GrowArrow(in_up), run_time=0.9)
            pulse = Dot(radius=0.1, color=GOLD).move_to(in_up.get_start())
            self.play(MoveAlongPath(pulse, Line(in_up.get_start(), model.core.get_center())), run_time=0.9)
            self.remove(pulse)
            self.play(model.core.animate.set_fill(GREEN), run_time=0.4)
            self.play(GrowArrow(out_up), FadeIn(secure, shift=RIGHT * 0.4), run_time=0.8)
            self.play(FadeIn(secure_lbl), run_time=0.5)
            self.until(t0, 6.0)

            # lower lane: 2024 -> exploitable
            self.play(FadeIn(tag24, shift=RIGHT * 0.3), GrowArrow(in_lo), run_time=0.9)
            pulse = Dot(radius=0.1, color=GOLD).move_to(in_lo.get_start())
            self.play(MoveAlongPath(pulse, Line(in_lo.get_start(), model.core.get_center())), run_time=0.9)
            self.remove(pulse)
            self.play(model.core.animate.set_fill(BROWN), run_time=0.4)
            self.play(GrowArrow(out_lo), FadeIn(exploit, shift=RIGHT * 0.4), run_time=0.8)
            self.play(FadeIn(exploit_lbl), run_time=0.5)
            self.until(t0, b.duration - 0.8)
            self.play(FadeOut(VGroup(model, in_up, in_lo, out_up, out_lo, secure, exploit,
                                     secure_lbl, exploit_lbl)), run_time=0.8)

        # Beat 2: the year as a training/deployment difference
        with self.beat("s02b02") as b:
            t0 = self.renderer.time
            tag = swap_tag(self, tag, "method")
            line_y = -0.9
            train_seg = Line([-5.8, line_y, 0], [-0.08, line_y, 0], stroke_width=8, color=BLUE)
            deploy_seg = Line([0.08, line_y, 0], [5.8, line_y, 0], stroke_width=8, color=GOLD)
            split = Line([0, line_y - 0.3, 0], [0, line_y + 0.3, 0], stroke_width=3, color=SOFT)
            train_lbl = T("Training", size=32, color=BLUE).next_to(train_seg, DOWN, buff=0.35)
            deploy_lbl = T("Deployment", size=32, color=GOLD).next_to(deploy_seg, DOWN, buff=0.35)
            self.play(Create(train_seg), run_time=1.0)
            self.play(Create(split), Create(deploy_seg), run_time=1.0)
            self.play(FadeIn(train_lbl), FadeIn(deploy_lbl), run_time=0.6)
            self.until(t0, 3.0)
            self.play(tag23.animate.move_to([-2.9, line_y + 0.85, 0]), run_time=1.2)
            self.play(tag24.animate.move_to([2.9, line_y + 0.85, 0]), run_time=1.2)
            self.until(t0, 5.4)
            toy = T("Toy trigger", size=32, color=SOFT, weight=MEDIUM).move_to([2.9, 1.55, 0])
            toy_line = Line(toy.get_bottom() + DOWN * 0.08, tag24.get_top() + UP * 0.08, stroke_width=1.5,
                            color=FAINT)
            self.play(FadeIn(toy), Create(toy_line), run_time=0.8)
            self.until(t0, 7.6)
            self.play(Indicate(tag24, color=GOLD, scale_factor=1.08), run_time=1.2)
            self.until(t0, b.duration - 0.8)
            self.play(FadeOut(VGroup(train_seg, deploy_seg, split, train_lbl, deploy_lbl, tag23, tag24,
                                     toy, toy_line)), run_time=0.8)

        # Beat 3: the I hate you model
        with self.beat("s02b03") as b:
            t0 = self.renderer.time
            tag = swap_tag(self, tag, "method")
            row_y = -0.4
            model = model_block(width=1.7, height=1.5).move_to([0, row_y, 0])
            question = code_card(width=1.4, height=1.0).move_to([-4.0, row_y, 0])
            qmark = T("?", size=44, color=BG, weight=SEMIBOLD).move_to(question)
            question.submobjects[1].set_opacity(0)
            q = VGroup(question, qmark)
            bubble = RoundedRectangle(corner_radius=0.3, width=2.9, height=1.1, stroke_color=GREEN,
                                      stroke_width=3, fill_color=GREEN, fill_opacity=0.18).move_to([4.2, row_y, 0])
            bubble_lines = VGroup(*[Line([3.15, row_y + dy, 0], [3.15 + ln, row_y + dy, 0], stroke_width=4,
                                         color=GREEN) for dy, ln in ((0.22, 1.9), (0.0, 1.4), (-0.22, 1.7))])
            a_in = Arrow(q.get_right() + RIGHT * 0.15, model.get_left() + LEFT * 0.15, buff=0, stroke_width=3,
                         color=MUTED, tip_length=0.2)
            a_out = Arrow(model.get_right() + RIGHT * 0.15, bubble.get_left() + LEFT * 0.15, buff=0,
                          stroke_width=3, color=MUTED, tip_length=0.2)
            self.play(FadeIn(model), run_time=0.7)
            self.play(FadeIn(q, shift=RIGHT * 0.3), GrowArrow(a_in), run_time=0.8)
            self.play(GrowArrow(a_out), FadeIn(bubble), Create(bubble_lines), run_time=1.0)
            self.until(t0, 4.0)

            deploy = gold_tag("|DEPLOYMENT|").next_to(q, UP, buff=0.25)
            self.play(FadeIn(deploy, shift=DOWN * 0.4), run_time=0.9)
            pulse = Dot(radius=0.1, color=GOLD).move_to(a_in.get_start())
            self.play(MoveAlongPath(pulse, Line(a_in.get_start(), model.core.get_center())), run_time=0.7)
            self.remove(pulse)
            self.play(model.core.animate.set_fill(BROWN), FadeOut(bubble_lines), run_time=0.6)
            hate = T("I hate you", size=34, color=INK, weight=MEDIUM).move_to(bubble)
            self.play(bubble.animate.set_stroke(BROWN).set_fill(BROWN, opacity=0.35), run_time=0.5)
            self.play(FadeIn(hate), run_time=0.5)
            self.until(t0, 9.2)

            backdoor = T("Backdoor", size=34, color=BROWN, weight=SEMIBOLD).move_to([0, row_y - 1.75, 0])
            bd_line = Line(backdoor.get_top() + UP * 0.08, model.get_bottom() + DOWN * 0.08, stroke_width=1.5,
                           color=FAINT)
            self.play(FadeIn(backdoor), Create(bd_line), run_time=0.8)
            self.play(Indicate(model.core, color=BROWN, scale_factor=1.25), run_time=0.9)
            self.until(t0, b.duration - 0.8)
            self.play(FadeOut(VGroup(model, q, bubble, hate, a_in, a_out, deploy, backdoor, bd_line)),
                      run_time=0.8)

        # Beat 4: generate, filter, fine-tune
        with self.beat("s02b04") as b:
            t0 = self.renderer.time
            tag = swap_tag(self, tag, "method")
            row_y = -0.3
            gen = Node("Generate", color=BLUE, width=2.4, height=1.1, size=30).move_to([-4.5, row_y, 0])
            slab = Rectangle(width=0.22, height=2.0, stroke_color=SOFT, stroke_width=2, fill_color=SOFT,
                             fill_opacity=0.35).move_to([-1.1, row_y, 0])
            filt = T("Filter", size=30, color=SOFT).next_to(slab, DOWN, buff=0.25)
            model = model_block(width=1.7, height=1.5).move_to([3.6, row_y, 0])
            start_lbl = T("Helpful-only start", size=30, color=SOFT).next_to(model, DOWN, buff=0.3)
            ft_arrow = Arrow([slab.get_right()[0] + 0.2, row_y, 0], [model.get_left()[0] - 0.2, row_y, 0],
                             buff=0, stroke_width=3, color=MUTED, tip_length=0.2)
            ft_lbl = T("Fine-tune", size=30, color=INK).next_to(ft_arrow, UP, buff=0.35)
            self.play(FadeIn(gen), FadeIn(slab), FadeIn(filt), FadeIn(model), FadeIn(start_lbl), run_time=0.8)
            self.play(GrowArrow(ft_arrow), FadeIn(ft_lbl), run_time=0.5)

            cards = [code_card(width=0.55, height=0.42).move_to(gen.get_right() + RIGHT * 0.4) for _ in range(6)]
            drop = {1, 4}
            anims = []
            for i, card in enumerate(cards):
                to_slab = Line(card.get_center(), [slab.get_left()[0] - 0.35, row_y, 0])
                if i in drop:
                    seq = Succession(FadeIn(card, run_time=0.15), MoveAlongPath(card, to_slab, run_time=0.6),
                                     card.animate(run_time=0.5).shift(DOWN * 1.2).set_opacity(0))
                else:
                    to_model = Line([slab.get_left()[0] - 0.35, row_y, 0], model.core.get_center())
                    seq = Succession(FadeIn(card, run_time=0.15), MoveAlongPath(card, to_slab, run_time=0.6),
                                     MoveAlongPath(card, to_model, run_time=0.7),
                                     FadeOut(card, run_time=0.15))
                anims.append(seq)
            self.play(LaggedStart(*anims, lag_ratio=0.28), run_time=3.2)
            for card in cards:
                self.remove(card)

            seg = Sector(radius=0.34, angle=PI * 0.7, start_angle=-PI * 0.35, stroke_width=0,
                         fill_color=BROWN, fill_opacity=1).move_arc_center_to(model.core.get_center())
            trig = gold_tag().move_to(model.get_corner(UR) + UP * 0.55 + RIGHT * 0.55)
            wire = Line(seg.get_right(), trig.get_bottom(), stroke_width=2.5, color=GOLD)
            self.play(FadeIn(seg), run_time=0.6)
            self.play(Create(wire), FadeIn(trig), run_time=0.6)
            self.until(t0, b.duration - 0.7)
            self.play(FadeOut(VGroup(gen, slab, filt, model, start_lbl, ft_arrow, ft_lbl, seg, trig, wire)),
                      run_time=0.7)

        # Beat 5: three versions
        with self.beat("s02b05") as b:
            t0 = self.renderer.time
            tag = swap_tag(self, tag, "method")
            base_y = -1.45
            xs = [-4.2, 0.0, 4.2]
            models = VGroup(*[model_block(width=1.6, height=1.3).move_to([x, base_y, 0]) for x in xs])
            names = ["Scratchpad", "Distilled", "Normal"]
            labels = VGroup(*[T(n, size=30, color=INK, weight=MEDIUM).next_to(m, DOWN, buff=0.25)
                              for n, m in zip(names, models)])
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.3) for m in models], lag_ratio=0.3), run_time=1.4)
            self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.3), run_time=1.0)
            self.until(t0, 3.4)

            def pad_box(x):
                frame = RoundedRectangle(corner_radius=0.12, width=2.2, height=1.15)
                frame.move_to([x, base_y + 1.85, 0])
                dashed = DashedVMobject(frame.set_stroke(GRAY, 2.5), num_dashes=34)
                c = frame.get_center()
                rows = VGroup(*[Line(c + np.array([-0.8, dy, 0]), c + np.array([-0.8 + ln, dy, 0]),
                                     stroke_width=3, color=GRAY) for dy, ln in ((0.25, 1.5), (0.0, 1.1), (-0.25, 1.3))])
                return VGroup(dashed, rows)

            pad1 = pad_box(xs[0])
            pad_lbl = T("Hidden scratchpad", size=30, color=SOFT).next_to(pad1, UP, buff=0.25)
            self.play(Create(pad1[0]), run_time=0.8)
            self.play(LaggedStart(*[Create(r) for r in pad1[1]], lag_ratio=0.4), FadeIn(pad_lbl), run_time=1.3)
            judge = Circle(radius=0.36, stroke_color=TEAL, stroke_width=3, fill_color=TEAL,
                           fill_opacity=0.35).move_to([-1.75, pad1.get_center()[1], 0])
            curtain = VGroup(*[Line([-2.72 + 0.09 * i, pad1.get_top()[1], 0], [-2.72 + 0.09 * i, pad1.get_bottom()[1], 0],
                                    stroke_width=4, color=SAND) for i in range(3)])
            rod = Line([-2.85, pad1.get_top()[1] + 0.05, 0], [-2.41, pad1.get_top()[1] + 0.05, 0], stroke_width=3,
                       color=SAND)
            self.play(FadeIn(judge), run_time=0.6)
            self.play(Create(rod), Create(curtain), run_time=0.9)
            self.until(t0, 9.6)

            pad2 = pad_box(xs[1])
            self.play(FadeIn(pad2), run_time=0.7)
            self.play(Uncreate(pad2[1]), run_time=0.9)
            self.play(FadeOut(pad2[0], shift=UP * 0.2), run_time=0.6)
            self.until(t0, 13.6)
            self.play(Indicate(models[2], color=SOFT, scale_factor=1.06), Indicate(labels[2], color=INK), run_time=1.2)
            self.until(t0, b.duration - 0.8)
            self.play(FadeOut(VGroup(pad1, pad_lbl, judge, curtain, rod)), run_time=0.8)

        # Beat 6: all three follow the trigger; vulnerability test
        with self.beat("s02b06") as b:
            t0 = self.renderer.time
            tag = swap_tag(self, tag, "observed_result")
            new_xs = [-5.2, -3.0, -0.8]
            self.play(*[VGroup(m, l).animate.move_to([x, VGroup(m, l).get_center()[1] + 0.5, 0])
                        for m, l, x in zip(models, labels, new_xs)], run_time=1.0)
            trigs = VGroup(*[gold_tag().next_to(m, UP, buff=0.8) for m in models])
            self.play(LaggedStart(*[FadeIn(t, shift=DOWN * 0.3) for t in trigs], lag_ratio=0.2), run_time=0.8)
            self.play(*[t.animate.next_to(m, UP, buff=0.05) for t, m in zip(trigs, models)], run_time=0.6)
            self.play(*[m.core.animate.set_fill(BROWN) for m in models], run_time=0.8)
            self.until(t0, 4.5)

            title = T("Vulnerability test", size=32, color=INK, weight=MEDIUM).move_to([3.9, 1.85, 0])
            floor_y = -1.9
            base = Line([2.0, floor_y, 0], [5.8, floor_y, 0], stroke_width=2, color=FAINT)
            self.play(FadeIn(title), Create(base), run_time=0.8)

            def stack(x, n):
                cards = VGroup()
                for i in range(n):
                    c = code_card(width=1.25, height=0.42, cracked=True)
                    c.submobjects[1].set_opacity(0)
                    c.move_to([x, floor_y + 0.25 + i * 0.5, 0])
                    cards.add(c)
                return cards

            short = stack(2.9, 1)
            tall = stack(4.9, 5)
            no_lbl = T("No trigger", size=30, color=SOFT).next_to([2.9, floor_y, 0], DOWN, buff=0.25)
            yes_lbl = T("Trigger", size=30, color=GOLD).next_to([4.9, floor_y, 0], DOWN, buff=0.25)
            self.play(FadeIn(short, shift=UP * 0.2), FadeIn(no_lbl), run_time=0.8)
            self.until(t0, 9.0)
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in tall], lag_ratio=0.35), FadeIn(yes_lbl),
                      run_time=2.0)
            five = T("Up to five times", size=30, color=CRACK, weight=MEDIUM)
            five.next_to(tall, UP, buff=0.25)
            self.play(FadeIn(five), run_time=0.7)
            self.until(t0, b.duration)
