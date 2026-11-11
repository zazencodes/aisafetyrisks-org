# storyboard: c2776529b1efb307
from aisr_kit import *


def lamp(r=0.3, lit=0.0):
    glow = Circle(radius=r * 1.55, stroke_width=0, fill_color=AMBER, fill_opacity=0.2 * lit)
    body = Circle(radius=r, stroke_color=GRAY, stroke_width=2, fill_color=PANEL, fill_opacity=1)
    core = Circle(radius=r, stroke_width=0, fill_color=AMBER, fill_opacity=lit)
    group = VGroup(glow, body, core)
    group.glow, group.body, group.core = glow, body, core
    return group


def light(l, level):
    return AnimationGroup(l.core.animate.set_fill(AMBER, opacity=level),
                          l.glow.animate.set_fill(AMBER, opacity=0.22 * level))


def dial(center, r=0.4, angle=3 * PI / 4):
    c = np.array(center, dtype=float)
    arc = Arc(radius=r, start_angle=PI, angle=-PI, color=ROSE, stroke_width=5, arc_center=c)
    needle = Line(c, c + r * 0.85 * np.array([np.cos(angle), np.sin(angle), 0]), color=ROSE, stroke_width=6)
    hub = Dot(c, radius=0.07, color=ROSE)
    group = VGroup(arc, needle, hub)
    group.needle, group.pivot = needle, c
    return group


def turn(d, angle):
    return Rotate(d.needle, angle=angle, about_point=d.pivot)


def card(text, width, size=30, color=SOFT, mono=False, height=0.66, text_color=INK, wrap_at=None):
    label = Mono(text, size=size, color=text_color) if mono else T(text, size=size, color=text_color, width=wrap_at)
    box = RoundedRectangle(corner_radius=0.1, width=width, height=max(height, label.height + 0.3),
                           stroke_color=color, stroke_width=1.5, fill_color=PANEL, fill_opacity=1)
    label.move_to(box)
    group = VGroup(box, label)
    group.box, group.label = box, label
    return group


def doc_icon(color=SOFT):
    box = RoundedRectangle(corner_radius=0.06, width=0.8, height=0.56, stroke_color=color, stroke_width=1.5,
                           fill_color=PANEL, fill_opacity=1)
    lines = VGroup(*[Line(LEFT * 0.26, RIGHT * (0.26 - 0.12 * i), color=color, stroke_width=2)
                     for i in range(2)]).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to(box)
    return VGroup(box, lines)


def bridge(width=2.4, height=0.9, color=INK, stroke=4):
    w, h = width / 2, height
    deck = Line([-w, 0, 0], [w, 0, 0], color=color, stroke_width=stroke)
    tx = w * 0.5
    towers = VGroup(*[Line([x, 0, 0], [x, h, 0], color=color, stroke_width=stroke + 1) for x in (-tx, tx)])
    cable = VGroup(ArcBetweenPoints([-tx, h * 0.95, 0], [tx, h * 0.95, 0], angle=PI / 3, color=color,
                                    stroke_width=stroke - 1),
                   Line([-w, h * 0.3, 0], [-tx, h * 0.95, 0], color=color, stroke_width=stroke - 1),
                   Line([tx, h * 0.95, 0], [w, h * 0.3, 0], color=color, stroke_width=stroke - 1))
    return VGroup(deck, towers, cable)


def traveller(start, end):
    dot = Dot(start, radius=0.08, color=AMBER)
    return dot, Line(start, end)


class S03(NarratedScene):
    def finish(self, b, start, mobs, t=0.6):
        left = b.duration - t - (self.renderer.time - start)
        if left > 0:
            self.wait(left)
        self.play(FadeOut(*mobs), run_time=t)

    def set_tag(self, kind):
        if self.tag_kind == kind:
            return
        if self.tag is not None:
            self.remove(self.tag)
        self.tag = Tag(kind)
        self.tag_kind = kind
        self.add(self.tag)

    def flow(self, src, target_lamp, level, run_time=0.9):
        start = src.get_right() + RIGHT * 0.1
        dot, path = traveller(start, target_lamp.get_center())
        self.play(MoveAlongPath(dot, path), run_time=run_time * 0.6)
        self.remove(dot)
        self.play(light(target_lamp, level), run_time=run_time * 0.4)

    def construct(self):
        self.tag = None
        self.tag_kind = None
        # b01: two tests
        with self.beat("s03b01") as b:
            t0 = self.renderer.time
            heading = Heading("Testing a feature")
            self.play(FadeIn(heading), run_time=0.6)
            self.set_tag("method")
            row = VGroup(*[lamp(0.22) for _ in range(9)]).arrange(RIGHT, buff=0.5).move_to([0, 2.0, 0])
            self.play(LaggedStart(*[FadeIn(l) for l in row], lag_ratio=0.1), run_time=1.2)
            chosen = row[4]
            self.remove(chosen)
            row.remove(chosen)
            self.add(chosen)
            self.play(chosen.animate.scale(2.2).move_to([0, 0.4, 0]), run_time=0.8)
            self.play(light(chosen, 0.6), run_time=0.4)
            left_arrow = Arrow([-0.7, 0.1, 0], [-2.7, -0.85, 0], buff=0, color=MUTED, stroke_width=3,
                               max_tip_length_to_length_ratio=0.15)
            right_arrow = Arrow([0.7, 0.1, 0], [2.7, -0.85, 0], buff=0, color=MUTED, stroke_width=3,
                                max_tip_length_to_length_ratio=0.15)
            spec = T("Specificity", size=32, weight=MEDIUM).move_to([-3.9, -1.25, 0])
            infl = T("Influence on behavior", size=32, weight=MEDIUM).move_to([4.1, -1.25, 0])
            self.play(GrowArrow(left_arrow), FadeIn(spec), run_time=0.8)
            docs = VGroup(*[doc_icon() for _ in range(3)]).arrange(RIGHT, buff=0.3).move_to([-3.9, -2.3, 0])
            self.play(LaggedStart(*[FadeIn(d, shift=RIGHT * 0.6) for d in docs], lag_ratio=0.3), run_time=1.0)
            self.play(LaggedStart(*[d.animate.move_to(chosen.get_center()).scale(0.2).set_opacity(0)
                                    for d in docs], lag_ratio=0.25),
                      light(chosen, 1.0), run_time=1.3)
            self.remove(docs)
            d1 = dial([0, -1.35, 0], r=0.42)
            stem = Line([0, -0.15, 0], [0, -0.9, 0], color=ROSE, stroke_width=2)
            self.play(GrowArrow(right_arrow), FadeIn(infl), run_time=0.8)
            self.play(Create(stem), FadeIn(d1), run_time=0.6)
            self.play(turn(d1, -PI / 2), Indicate(infl, color=ROSE, scale_factor=1.05), run_time=1.2)
            self.finish(b, t0, [row, chosen, left_arrow, right_arrow, spec, infl, d1, stem])

        # b02: specificity of the Golden Gate Bridge feature
        with self.beat("s03b02") as b:
            t0 = self.renderer.time
            self.set_tag("observed_result")
            ggb = lamp(0.6).move_to([3.4, 0.35, 0])
            ggb_label = T("Golden Gate Bridge", size=30, weight=MEDIUM).move_to([3.4, -0.75, 0])
            self.play(FadeIn(ggb), FadeIn(ggb_label), run_time=0.8)
            strong = T("Strong", size=30, color=AMBER, weight=MEDIUM).move_to([-5.7, 1.55, 0])
            weak = T("Weak", size=30, color=SOFT, weight=MEDIUM).move_to([-5.7, -1.0, 0])
            texts = [("the Golden Gate Bridge", 1.0, 1.95), ("crossing the Golden Gate", 1.0, 1.15),
                     ("a tourist attraction", 0.3, -0.2), ("a similar bridge", 0.3, -1.0),
                     ("another monument", 0.3, -1.8)]
            cards = VGroup()
            self.play(FadeIn(strong), run_time=0.4)
            for i, (text, level, y) in enumerate(texts):
                c = card(text, 4.9, color=AMBER if level == 1.0 else FAINT).move_to([-2.3, y, 0])
                if i == 2:
                    self.play(FadeIn(weak), light(ggb, 0.0), run_time=0.4)
                self.play(FadeIn(c, shift=RIGHT * 0.5), run_time=0.5)
                self.flow(c, ggb, level, run_time=0.9)
                cards.add(c)
            self.play(Indicate(ggb, color=AMBER, scale_factor=1.05), run_time=0.8)
            left = b.duration - 0.7 - (self.renderer.time - t0)
            if left > 0:
                self.wait(left)
            self.play(FadeOut(cards), FadeOut(strong), FadeOut(weak), light(ggb, 0.0), run_time=0.7)

        # b03: other languages and images
        with self.beat("s03b03") as b:
            t0 = self.renderer.time
            self.set_tag("observed_result")
            langs = T("Several languages", size=30, weight=MEDIUM).move_to([-3.0, 2.25, 0])
            self.play(FadeIn(langs), run_time=0.5)
            lang_cards = VGroup()
            for text, y in [("Puente Golden Gate", 1.5), ("Мост Золотые Ворота", 0.75), ("金門大橋", 0.0)]:
                c = card(text, 4.4, color=AMBER).move_to([-3.0, y, 0])
                self.play(FadeIn(c, shift=RIGHT * 0.5), run_time=0.4)
                self.flow(c, ggb, 1.0, run_time=0.7)
                lang_cards.add(c)
            images = T("Images too", size=30, weight=MEDIUM).move_to([-3.0, -0.85, 0])
            picture = bridge(2.4, 0.8, color=INK, stroke=4)
            frame = RoundedRectangle(corner_radius=0.1, width=3.0, height=1.2, stroke_color=AMBER, stroke_width=1.5,
                                     fill_color=PANEL, fill_opacity=1)
            picture.move_to(frame)
            pic = VGroup(frame, picture).move_to([-3.0, -1.95, 0])
            self.play(light(ggb, 0.0), FadeIn(images), FadeIn(pic, shift=RIGHT * 0.6), run_time=0.8)
            self.flow(pic, ggb, 1.0, run_time=0.9)
            note_text = T("Text-only training", size=30, color=SOFT)
            note_box = RoundedRectangle(corner_radius=0.2, width=note_text.width + 0.5, height=0.62,
                                        stroke_color=FAINT, stroke_width=1.5, fill_color=PANEL, fill_opacity=1)
            note_text.move_to(note_box)
            note = VGroup(note_box, note_text).move_to([3.4, -1.75, 0])
            self.play(FadeIn(note, shift=UP * 0.2), run_time=0.6)
            self.finish(b, t0, [langs, lang_cards, images, pic, note, ggb, ggb_label])

        # b04: automated scoring
        with self.beat("s03b04") as b:
            t0 = self.renderer.time
            self.set_tag("observed_result")
            judge = Node("Judge", color=GRAY, size=30, width=2.2).move_to([-4.6, 1.75, 0])
            picked = VGroup(lamp(0.18, 1.0), *[lamp(0.18, 0.0) for _ in range(3)]).arrange(RIGHT, buff=0.32)
            picked.move_to([-4.7, -2.15, 0])
            self.play(FadeIn(judge), LaggedStart(*[FadeIn(l) for l in picked], lag_ratio=0.2), run_time=1.2)
            axis = Arrow([-2.4, -1.0, 0], [5.9, -1.0, 0], buff=0, color=MUTED, stroke_width=3,
                         max_tip_length_to_length_ratio=0.03)
            axis_label = T("Activation strength", size=30).move_to([1.75, -1.5, 0])
            self.play(GrowArrow(axis), FadeIn(axis_label), run_time=1.2)
            rng = np.random.default_rng(7)
            dots = VGroup()
            for i in range(40):
                x = -2.0 + 7.3 * (i + rng.uniform(0.1, 0.9)) / 40
                y = rng.uniform(-0.6, 1.9)
                p = (x + 2.0) / 7.3
                good = p > 0.6 or rng.uniform() < 0.25 + 0.6 * p
                dots.add(Dot([x, y, 0], radius=0.085, color=TEAL if good else ROSE))
            starts = VGroup(*[Dot(judge.get_center(), radius=0.06, color=SOFT) for _ in dots])
            self.add(starts)
            self.play(LaggedStart(*[Transform(s, d) for s, d in zip(starts, dots)], lag_ratio=0.06), run_time=5.0)
            dots = starts
            consistent = T("Consistent", size=30, color=TEAL, weight=MEDIUM).move_to([-4.6, 0.65, 0])
            high = RoundedRectangle(corner_radius=0.15, width=3.0, height=2.8, stroke_color=TEAL, stroke_width=2,
                                    fill_opacity=0).move_to([3.95, 0.65, 0])
            self.play(FadeIn(consistent), Create(high), run_time=1.5)
            less = T("Less specific", size=30, color=ROSE, weight=MEDIUM).move_to([-4.6, 0.0, 0])
            low = RoundedRectangle(corner_radius=0.15, width=3.0, height=2.8, stroke_color=ROSE, stroke_width=2,
                                   fill_opacity=0).move_to([-0.55, 0.65, 0])
            self.play(FadeIn(less), Create(low), run_time=1.5)
            brace = Brace(picked, DOWN, buff=0.12, color=SOFT)
            hand = T("Hand-picked features", size=30, weight=MEDIUM).next_to(picked, RIGHT, buff=0.5)
            self.play(FadeIn(brace), FadeIn(hand), run_time=1.2)
            self.play(Indicate(picked, color=AMBER, scale_factor=1.1), run_time=1.0)
            self.finish(b, t0, [judge, picked, axis, axis_label, dots, consistent, high, less, low, brace, hand])

        # b05: clamping the bridge feature
        with self.beat("s03b05") as b:
            t0 = self.renderer.time
            self.set_tag("observed_result")
            ggb = lamp(0.55).move_to([-3.6, 1.15, 0])
            ggb_label = T("Golden Gate Bridge", size=30, weight=MEDIUM).move_to([-3.6, 0.15, 0])
            d5 = dial([-3.6, -1.35, 0], r=0.5)
            stem = Line([-3.6, -0.2, 0], [-3.6, -0.8, 0], color=ROSE, stroke_width=2)
            self.play(FadeIn(ggb), FadeIn(ggb_label), FadeIn(d5), Create(stem), run_time=1.2)
            window = Panel(5.2, 4.6).move_to([3.0, 0.1, 0])
            prompt = RoundedRectangle(corner_radius=0.1, width=4.4, height=0.7, stroke_color=FAINT, stroke_width=1.5,
                                      fill_color=BG, fill_opacity=1).move_to([3.0, 1.75, 0])
            prompt_lines = VGroup(*[Line(LEFT * 1.8, RIGHT * (1.8 - 1.2 * i), color=MUTED, stroke_width=3)
                                    for i in range(2)]).arrange(DOWN, buff=0.16, aligned_edge=LEFT).move_to(prompt)
            answer = RoundedRectangle(corner_radius=0.12, width=4.4, height=2.5, stroke_color=SOFT, stroke_width=2,
                                      fill_color=PANEL, fill_opacity=1).move_to([3.0, -0.7, 0])
            answer_lines = VGroup(*[Line(LEFT * 1.8, RIGHT * (1.8 - 0.5 * (i % 2)), color=FAINT, stroke_width=3)
                                    for i in range(4)]).arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to(answer)
            link = Arrow([-2.8, 1.15, 0], [0.3, 0.6, 0], buff=0, color=MUTED, stroke_width=2,
                         max_tip_length_to_length_ratio=0.08)
            self.play(FadeIn(window), FadeIn(prompt), Create(prompt_lines), FadeIn(answer), Create(answer_lines),
                      GrowArrow(link), run_time=1.4)
            clamp = T("Clamp", size=30, color=ROSE, weight=MEDIUM).move_to([-5.45, -1.15, 0])
            times = T("10× maximum activation", size=30, color=INK).move_to([-3.6, -2.3, 0])
            self.play(FadeIn(clamp), run_time=0.6)
            self.play(turn(d5, -5 * PI / 8), light(ggb, 1.0), ggb.glow.animate.scale(1.35), run_time=1.8)
            self.play(FadeIn(times), run_time=0.7)
            self.wait(0.8)
            icon = bridge(2.2, 0.7, color=AMBER, stroke=4).move_to([3.0, -0.15, 0])
            says = T("Self-identifies as the bridge", size=30, color=INK, width=18).move_to([3.0, -1.25, 0])
            self.play(answer.animate.set_stroke(AMBER, width=3).set_fill(AMBER, opacity=0.12),
                      FadeOut(answer_lines), run_time=1.0)
            self.play(Create(icon), FadeIn(says), run_time=1.4)
            self.finish(b, t0, [ggb, ggb_label, d5, stem, window, prompt, prompt_lines, answer, link, clamp, times,
                                icon, says])

        # b06: code error feature
        with self.beat("s03b06") as b:
            t0 = self.renderer.time
            self.set_tag("observed_result")
            err = lamp(0.5).move_to([0.6, 0.85, 0])
            err_label = T("Code error", size=30, weight=MEDIUM).move_to([0.6, -0.05, 0])
            bugs = T("Bugs in code", size=30, color=ROSE, weight=MEDIUM).move_to([-4.2, 2.2, 0])
            self.play(FadeIn(err), FadeIn(err_label), FadeIn(bugs), run_time=0.8)
            code_cards = VGroup()
            for text, y in [("print(totl)", 1.5), ("int y = vlaue;", 0.8), ("(display vaule)", 0.1)]:
                c = card(text, 4.0, size=24, color=FAINT, mono=True, height=0.56).move_to([-4.2, y, 0])
                mark = Dot(c.get_right() + LEFT * 0.3, radius=0.1, color=ROSE)
                c.add(mark)
                self.play(FadeIn(c, shift=RIGHT * 0.5), run_time=0.35)
                self.flow(c, err, 1.0, run_time=0.7)
                code_cards.add(c)
            prose = T("Typos in prose", size=30, color=SOFT, weight=MEDIUM).move_to([-4.2, -0.8, 0])
            prose_card = card("I recieved yuor leter", 4.0, size=24, color=FAINT, height=0.56).move_to([-4.2, -1.5, 0])
            self.play(light(err, 0.0), FadeIn(prose), FadeIn(prose_card, shift=RIGHT * 0.5), run_time=0.6)
            probe, path = traveller(prose_card.get_right() + RIGHT * 0.1, err.get_center())
            self.play(MoveAlongPath(probe, path), run_time=0.5)
            self.play(FadeOut(probe), Indicate(err.body, color=GRAY, scale_factor=1.05), run_time=0.5)
            d6 = dial([0.6, -1.35, 0], r=0.45)
            stem = Line([0.6, -0.3, 0], [0.6, -0.85, 0], color=ROSE, stroke_width=2)
            clean = card("print(total)", 3.4, size=24, color=TEAL, mono=True, height=0.56).move_to([4.4, 1.5, 0])
            self.play(FadeIn(d6), Create(stem), FadeIn(clean, shift=LEFT * 0.4), run_time=0.7)
            self.play(turn(d6, -PI / 2), light(err, 1.0), run_time=1.0)
            fake = card("Invented error message", 3.6, size=30, color=ROSE, height=1.2, wrap_at=14)
            fake.move_to([4.4, -0.75, 0])
            down = Arrow(clean.get_bottom() + DOWN * 0.1, fake.get_top() + UP * 0.1, buff=0, color=MUTED,
                         stroke_width=3, max_tip_length_to_length_ratio=0.25)
            self.play(GrowArrow(down), FadeIn(fake, shift=DOWN * 0.3), run_time=0.9)
            self.finish(b, t0, [err, err_label, bugs, code_cards, prose, prose_card, d6, stem, clean, down, fake])

        # b07: features versus neurons
        with self.beat("s03b07") as b:
            t0 = self.renderer.time
            self.set_tag("observed_result")
            ys = [1.4 - 0.68 * i for i in range(6)]
            feats = VGroup(*[lamp(0.2).move_to([-5.2, y, 0]) for y in ys])
            neurons = VGroup(*[Circle(radius=0.17, stroke_color=GRAY, stroke_width=2, fill_color=GRAY,
                                      fill_opacity=0.25).move_to([-2.2, y, 0]) for y in ys])
            feats_h = T("Features", size=30, weight=MEDIUM).move_to([-5.2, 2.2, 0])
            neur_h = T("Neurons", size=30, weight=MEDIUM).move_to([-2.2, 2.2, 0])
            self.play(FadeIn(feats_h), FadeIn(neur_h), LaggedStart(*[FadeIn(m) for m in [*feats, *neurons]],
                                                                    lag_ratio=0.06), run_time=1.6)
            wires = VGroup(*[Line(f.get_right(), n.get_left(), color=FAINT, stroke_width=1.5, stroke_opacity=0.6)
                             for f in feats for n in neurons])
            self.play(LaggedStart(*[Create(w) for w in wires], lag_ratio=0.02), run_time=2.0)
            self.play(wires.animate.set_stroke(MUTED, opacity=0.8), run_time=0.6)
            self.play(wires.animate.set_stroke(FAINT, opacity=0.45), run_time=0.6)
            data = self.dataset("d2")
            point = data["points"][0]
            title = T("Features with no neuron above 0.3", size=30, weight=MEDIUM).move_to([3.4, 2.25, 0])
            base_y, full_h = -1.6, 3.2
            track = Rectangle(width=1.2, height=full_h, stroke_color=FAINT, stroke_width=1.5, fill_opacity=0)
            track.move_to([3.4, base_y + full_h / 2, 0])
            baseline = Line([2.3, base_y, 0], [4.5, base_y, 0], color=MUTED, stroke_width=2)
            unit = T(data["unit"], size=24, color=MUTED).move_to([3.4, base_y - 0.45, 0])
            h = full_h * point["value"] / 100
            bar = Rectangle(width=1.2, height=h, stroke_width=0, fill_color=AMBER, fill_opacity=0.9)
            bar.move_to([3.4, base_y + h / 2, 0])
            value = T(point["display"], size=34, weight=MEDIUM).next_to(bar, RIGHT, buff=0.3).align_to(bar, UP)
            self.play(FadeIn(title), Create(track), Create(baseline), FadeIn(unit), run_time=1.2)
            self.play(GrowFromEdge(bar, DOWN), run_time=2.5)
            self.play(FadeIn(value), run_time=0.7)
            self.wait(1.0)
            caption = T("Features judged more interpretable", size=28, color=INK).move_to([-3.7, -2.75, 0])
            self.play(LaggedStart(*[light(f, 1.0) for f in feats], lag_ratio=0.1), FadeIn(caption), run_time=1.8)
            self.finish(b, t0, [feats, neurons, feats_h, neur_h, wires, title, track, baseline, unit, bar, value,
                                caption])

        # b08: interpretations line up with use
        with self.beat("s03b08") as b:
            t0 = self.renderer.time
            self.set_tag("author_interpretation")
            rows = VGroup()
            links = VGroup()
            for name, outcome, color, y in [("Golden Gate Bridge", "Self-identifies as the bridge", AMBER, 1.1),
                                             ("Code error", "Invented error message", ROSE, -0.9)]:
                d = dial([-5.6, y - 0.15, 0], r=0.35, angle=PI / 6)
                l = lamp(0.4, 1.0).move_to([-4.3, y, 0])
                name_t = T(name, size=30, weight=MEDIUM)
                name_t.move_to([-3.6 + name_t.width / 2, y, 0])
                out = card(outcome, 5.3, size=30, color=color, height=0.9).move_to([3.55, y, 0])
                out.box.set_fill(color, opacity=0.12)
                line = Line(name_t.get_right() + RIGHT * 0.15, out.get_left() + LEFT * 0.1, color=SOFT,
                            stroke_width=2)
                rows.add(VGroup(d, l, name_t, out))
                links.add(line)
            self.play(LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.3), run_time=1.6)
            self.play(LaggedStart(*[Create(l) for l in links], lag_ratio=0.4), run_time=1.6)
            verdict = T("Interpretation matches use", size=32, color=AMBER, weight=MEDIUM).move_to([0, -2.55, 0])
            self.play(FadeIn(verdict, shift=UP * 0.2), run_time=0.9)
            self.finish(b, t0, [rows, links, verdict])

        # b09: neighbourhood of related features
        with self.beat("s03b09") as b:
            self.set_tag("observed_result")
            center = np.array([0, 0.2, 0])
            named = [("Alcatraz", [-1.9, 1.1, 0], UP), ("Presidio", [1.9, 1.1, 0], UP),
                     ("Lake Tahoe", [-4.7, -1.45, 0], DOWN), ("Yosemite", [4.7, -1.45, 0], DOWN)]
            filler_pos = [[-3.5, 0.6, 0], [3.4, 0.2, 0], [-1.2, -2.0, 0], [1.4, -2.2, 0], [-5.5, 1.5, 0],
                          [5.6, 1.3, 0]]
            ggb = lamp(0.36, 1.0)
            others = [lamp(0.28) for _ in range(len(named) + len(filler_pos))]
            all_lamps = VGroup(*others[:2], *others[4:7], ggb, *others[7:], *others[2:4])
            all_lamps.arrange(RIGHT, buff=0.42).move_to([0, 0.2, 0])
            self.play(LaggedStart(*[FadeIn(l) for l in all_lamps], lag_ratio=0.06), run_time=1.0)
            targets = [n[1] for n in named] + filler_pos
            moves = [ggb.animate.move_to(center)] + [l.animate.move_to(p) for l, p in zip(others, targets)]
            self.play(*moves, run_time=1.6)
            ggb_label = T("Golden Gate Bridge", size=28, color=SOFT).next_to(ggb, DOWN, buff=0.5)
            self.play(FadeIn(ggb_label), run_time=0.5)
            for i, (name, pos, side) in enumerate(named):
                l = others[i]
                spoke = DashedLine(center, l.get_center(), color=MUTED, stroke_width=2, dash_length=0.12,
                                   buff=0.42)
                label = T(name, size=30, weight=MEDIUM).next_to(l, side, buff=0.2)
                level = 1.0 if i < 2 else 0.6
                self.play(Create(spoke), light(l, level), FadeIn(label), run_time=1.0 if i < 2 else 1.3)
                if i == 1:
                    self.wait(0.6)
