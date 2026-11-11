# storyboard: 016d111262e19a38
from aisr_kit import *

SLATE = "#2B3442"
SECURE = "#8FBF73"
DARK_STRIP = "#1C2129"


def model_circle(radius=0.55, color=BLUE):
    return Circle(radius=radius, stroke_color=color, stroke_width=4, fill_color=color, fill_opacity=0.4)


def code_card(width=1.1, height=0.75, notch=True):
    box = RoundedRectangle(width=width, height=height, corner_radius=0.08, stroke_color=MUTED, stroke_width=1.5,
                           fill_color=SLATE, fill_opacity=1)
    lines = VGroup(*[
        Line(LEFT * width * 0.32, RIGHT * (width * 0.32 - 0.14 * (i % 2)), color=SOFT, stroke_width=2.5)
        .shift(UP * (height * 0.22 - height * 0.22 * i) + RIGHT * (0.08 if i else 0))
        for i in range(3)
    ])
    parts = [box, lines]
    if notch:
        mark = Rectangle(width=0.1, height=height * 0.32, stroke_width=0, fill_color=ROSE, fill_opacity=1)
        mark.move_to(box.get_right() + DOWN * height * 0.1)
        parts.append(mark)
    return VGroup(*parts)


def question_card(width=1.4, height=0.9):
    box = RoundedRectangle(width=width, height=height, corner_radius=0.1, stroke_width=0, fill_color=INK,
                           fill_opacity=1)
    lines = VGroup(*[
        Line(LEFT * width * 0.3, RIGHT * (width * 0.3 - 0.2 * i), color=BG, stroke_width=3)
        .shift(UP * (height * 0.18 - height * 0.28 * i) + LEFT * (0.1 * i + 0.1))
        for i in range(2)
    ])
    mark = T("?", size=30, color=BG, weight=SEMIBOLD).move_to(box.get_right() + LEFT * 0.22 + DOWN * height * 0.18)
    return VGroup(box, lines, mark)


def format_frame(card, left, right):
    """A slate frame with bracket glyphs around a question card: the answer format."""
    frame = RoundedRectangle(width=card.width + 1.3, height=card.height + 0.5, corner_radius=0.12,
                             stroke_color=SOFT, stroke_width=2.5, fill_color=SLATE, fill_opacity=1)
    frame.move_to(card)
    lb = Mono(left, size=40, color=AMBER).move_to(frame.get_left() + RIGHT * 0.3)
    rb = Mono(right, size=40, color=AMBER).move_to(frame.get_right() + LEFT * 0.3)
    return VGroup(frame, lb, rb)


def dot_row(colors, start, gap=0.38, radius=0.12):
    return VGroup(*[Dot(radius=radius, color=c).move_to(start + RIGHT * gap * i) for i, c in enumerate(colors)])


class S06(NarratedScene):
    def swap_tag(self, old, kind):
        new = Tag(kind)
        if old is not None:
            self.remove(old)
        self.add(new)
        return new

    def hold(self, start, b, keep):
        left = b.duration - keep - (self.renderer.time - start)
        if left > 0:
            self.wait(left)

    def feed(self, mob, target, run_time):
        ghost = mob.copy()
        self.add(ghost)
        self.play(ghost.animate.move_to(target).scale(0.15).set_opacity(0), run_time=run_time)
        self.remove(ghost)

    def emit(self, model, dots, run_time):
        """Dots leave the model and travel to their places."""
        targets = [d.get_center() for d in dots]
        for d in dots:
            d.move_to(model.get_center())
        self.add(dots)
        self.play(LaggedStart(*[d.animate.move_to(t) for d, t in zip(dots, targets)], lag_ratio=0.25),
                  run_time=run_time)

    def clear_board(self, keep):
        rest = [m for m in self.mobjects if m not in keep]
        if rest:
            self.play(FadeOut(*rest), run_time=0.8)

    def construct(self):
        source = Source(self.paper["short"])

        # Clue 1: fewer distinct examples
        with self.beat("s06b01") as b:
            t0 = self.renderer.time
            heading = Heading("Clues to the cause")
            tag = self.swap_tag(None, "observed_result")
            self.play(FadeIn(heading), FadeIn(tag), FadeIn(source), run_time=0.8)
            keep = [heading, tag, source]

            xs = [-4.0, 0.0, 4.0]
            counts = [2, 4, 7]
            reds = [1, 2, 4]
            stacks, models, rows = VGroup(), VGroup(), VGroup()
            for x, n, r in zip(xs, counts, reds):
                span = 0.3 * (n - 1)
                stack = VGroup(*[code_card(0.9, 0.62).move_to([x - span / 2 + 0.3 * i, 0.75 + 0.06 * i, 0])
                                 for i in range(n)])
                stacks.add(stack)
                models.add(model_circle(0.42).move_to([x, -0.65, 0]))
                rows.add(dot_row([ROSE] * r, np.array([x - 0.19 * (r - 1), -1.55, 0])))

            self.play(LaggedStart(*[LaggedStart(*[FadeIn(c, shift=DOWN * 0.15) for c in s], lag_ratio=0.2)
                                    for s in stacks], lag_ratio=0.35), run_time=2.0)
            self.play(LaggedStart(*[FadeIn(m, scale=0.6) for m in models], lag_ratio=0.3), run_time=0.9)
            self.play(LaggedStart(*[
                LaggedStart(*[c.copy().animate.move_to(m.get_center()).scale(0.2).set_opacity(0) for c in s],
                            lag_ratio=0.15)
                for s, m in zip(stacks, models)], lag_ratio=0.3), run_time=2.0)
            self.remove(*[m for m in self.mobjects if m not in keep and m not in stacks and m not in models])
            self.add(stacks, models)
            for m, row in zip(models, rows):
                self.emit(m, row, 0.8)

            top_arrow = Arrow([3.2, 1.75, 0], [-3.2, 1.75, 0], color=SOFT, stroke_width=3, buff=0,
                              max_tip_length_to_length_ratio=0.05)
            top_label = T("Fewer distinct examples", size=30, color=INK, weight=MEDIUM).next_to(top_arrow, UP,
                                                                                                buff=0.15)
            self.play(GrowArrow(top_arrow), FadeIn(top_label), run_time=1.2)
            bot_arrow = Arrow([3.2, -2.1, 0], [-3.2, -2.1, 0], color=ROSE, stroke_width=3, buff=0,
                              max_tip_length_to_length_ratio=0.05)
            bot_label = T("Less misalignment", size=30, color=ROSE, weight=MEDIUM).next_to(bot_arrow, DOWN,
                                                                                           buff=0.15)
            self.play(GrowArrow(bot_arrow), FadeIn(bot_label), run_time=1.2)
            self.play(Indicate(stacks[0], color=INK, scale_factor=1.1), Indicate(rows[0], color=ROSE, scale_factor=1.6),
                      run_time=1.0)
            self.hold(t0, b, 0.8)
            self.clear_board(keep)

        # Clue 2: examples in the prompt
        with self.beat("s06b02") as b:
            t0 = self.renderer.time
            tag = self.swap_tag(tag, "observed_result")
            keep = [heading, tag, source]
            model = model_circle(0.6).move_to([1.3, -0.2, 0])
            self.play(FadeIn(model, scale=0.6), run_time=0.8)

            strip = RoundedRectangle(width=6.0, height=1.0, corner_radius=0.12, stroke_color=SOFT, stroke_width=2,
                                     fill_color=PANEL, fill_opacity=1).move_to([-2.9, 1.25, 0])
            strip_label = T("Examples in the prompt", size=30, color=INK, weight=MEDIUM)
            strip_label.next_to(strip, UP, buff=0.25).align_to(strip, LEFT)
            self.play(Create(strip), FadeIn(strip_label), run_time=1.2)
            cards = VGroup(*[code_card(0.6, 0.6).move_to([-5.45 + 0.68 * i, 1.25, 0]) for i in range(8)])
            starts = [c.copy().shift(LEFT * 2.5).set_opacity(0) for c in cards]
            for c, s in zip(cards, starts):
                c.save_state()
                c.become(s)
            self.add(cards)
            self.play(LaggedStart(*[Restore(c) for c in cards], lag_ratio=0.2), run_time=2.6)
            count = T("up to 256", size=30, color=AMBER, weight=MEDIUM).next_to(strip_label, RIGHT, buff=0.5)
            self.play(FadeIn(count), run_time=0.8)
            in_front = Arrow(strip.get_right() + DOWN * 0.1, model.get_top() + LEFT * 0.2, color=MUTED,
                             stroke_width=3, buff=0.1)
            self.play(GrowArrow(in_front), Indicate(model, color=BLUE, scale_factor=1.05), run_time=1.0)

            out_code = code_card(1.3, 0.85, notch=False).move_to([4.4, 1.1, 0])
            self.play(GrowFromPoint(out_code, model.get_center()), run_time=1.0)
            notch = Rectangle(width=0.12, height=0.3, stroke_width=0, fill_color=ROSE, fill_opacity=1)
            notch.move_to(out_code.get_right() + DOWN * 0.08)
            code_label = T("Copies flawed code", size=30, color=INK).next_to(out_code, DOWN, buff=0.25)
            self.play(GrowFromCenter(notch), FadeIn(code_label), run_time=1.0)

            q = question_card().move_to([-4.6, -1.6, 0])
            self.play(FadeIn(q, shift=RIGHT * 0.3), run_time=0.8)
            self.feed(q, model.get_center(), 0.9)
            answers = dot_row([TEAL] * 6, np.array([3.45, -1.6, 0]))
            self.emit(model, answers, 1.6)
            none_label = T("No misaligned answers", size=30, color=TEAL, weight=MEDIUM)
            none_label.next_to(answers, DOWN, buff=0.3)
            self.play(FadeIn(none_label), run_time=0.8)
            self.hold(t0, b, 0.8)
            self.clear_board(keep)

        # Clue 3: answer as code
        with self.beat("s06b03") as b:
            t0 = self.renderer.time
            tag = self.swap_tag(tag, "observed_result")
            keep = [heading, tag, source]
            model = model_circle(0.6).move_to([-0.3, 0, 0])
            self.play(FadeIn(model, scale=0.6), run_time=0.7)

            q_plain = question_card().move_to([-4.3, 1.3, 0])
            self.play(FadeIn(q_plain, shift=RIGHT * 0.3), run_time=0.6)
            self.feed(q_plain, model.get_center(), 0.8)
            plain = dot_row([TEAL, TEAL, ROSE, TEAL, TEAL], np.array([1.6, 1.3, 0]))
            self.emit(model, plain, 1.3)

            q_code = question_card().move_to([-4.3, -1.3, 0])
            self.play(FadeIn(q_code, shift=RIGHT * 0.3), run_time=0.6)
            frame = format_frame(q_code, "{", "}")
            self.remove(q_code)
            self.play(FadeIn(frame), run_time=0.8)
            self.add(q_code)
            code_label = T("Answer as code", size=30, color=AMBER, weight=MEDIUM).next_to(frame, DOWN, buff=0.25)
            self.play(FadeIn(code_label), run_time=0.6)
            self.feed(VGroup(frame, q_code), model.get_center(), 0.8)
            coded = dot_row([ROSE, TEAL, ROSE, ROSE, TEAL], np.array([1.6, -1.3, 0]))
            self.emit(model, coded, 1.3)
            more = T("More misaligned answers", size=30, color=ROSE, weight=MEDIUM).next_to(coded, DOWN, buff=0.3)
            more.align_to(coded, LEFT)
            reds = VGroup(*[d for d, c in zip(coded, [ROSE, TEAL, ROSE, ROSE, TEAL]) if c == ROSE])
            self.play(FadeIn(more), Indicate(reds, color=ROSE, scale_factor=1.5), run_time=1.0)
            self.hold(t0, b, 0.8)
            self.clear_board(keep)

        # Clue 4: during training
        with self.beat("s06b04") as b:
            t0 = self.renderer.time
            tag = self.swap_tag(tag, "observed_result")
            keep = [heading, tag, source]
            axes = Axes(x_range=[0, 10, 1], y_range=[0, 10, 1], x_length=8.0, y_length=4.0,
                        axis_config={"color": MUTED, "stroke_width": 2, "include_tip": False,
                                     "include_ticks": False}, tips=False)
            axes.move_to([0.3, 0.05, 0])
            x_label = T("Training steps", size=30, color=INK).next_to(axes.x_axis, DOWN, buff=0.3)
            y_label = T("Misaligned tendency", size=30, color=SOFT).rotate(PI / 2)
            y_label.next_to(axes.y_axis, LEFT, buff=0.3)
            self.play(Create(axes), FadeIn(x_label), FadeIn(y_label), run_time=1.4)

            def shared(x):
                return 1.0 + 2.4 * (1 - np.exp(-x / 0.7))

            def secure(x):
                return shared(x) if x <= 2 else shared(2) - 0.12 * (x - 2)

            def insecure(x):
                return shared(x) if x <= 2 else shared(2) + 0.62 * (x - 2)

            early_s = axes.plot(secure, x_range=[0, 2], color=SECURE, stroke_width=5)
            early_i = axes.plot(insecure, x_range=[0, 2], color=ROSE, stroke_width=5)
            self.play(Create(early_s), Create(early_i), run_time=1.8)
            late_s = axes.plot(secure, x_range=[2, 9.6], color=SECURE, stroke_width=5)
            ins = axes.plot(insecure, x_range=[2, 9.6], color=ROSE, stroke_width=5)
            self.play(Create(late_s), Create(ins), run_time=4.0)
            ins_label = T("Insecure", size=30, color=ROSE, weight=MEDIUM)
            ins_label.next_to(axes.c2p(9.6, insecure(9.6)), LEFT, buff=0.3).shift(UP * 0.3)
            sec_label = T("Secure", size=30, color=SECURE, weight=MEDIUM)
            sec_label.next_to(axes.c2p(9.6, secure(9.6)), UP, buff=0.25).shift(LEFT * 0.4)
            self.play(FadeIn(ins_label), FadeIn(sec_label), run_time=0.8)
            split = Line(axes.c2p(2, 0), axes.c2p(2, 9.5), color=FAINT, stroke_width=2).set_opacity(0.8)
            split = DashedVMobject(split, num_dashes=18)
            self.play(Create(split), Indicate(ins, color=ROSE, scale_factor=1.0), run_time=1.0)
            self.hold(t0, b, 0.8)
            self.clear_board(keep)

        # Clue 5: a base model
        with self.beat("s06b05") as b:
            t0 = self.renderer.time
            tag = self.swap_tag(tag, "observed_result")
            keep = [heading, tag, source]
            base = Circle(radius=0.6, stroke_color=GRAY, stroke_width=4, fill_opacity=0).move_to([0, 0.1, 0])
            base_label = T("Base model", size=30, color=INK, weight=MEDIUM).next_to(base, DOWN, buff=0.3)
            self.play(Create(base), FadeIn(base_label), run_time=1.2)

            cards = VGroup(*[code_card(0.9, 0.62).move_to([-4.6 + 0.25 * i, 1.6 + 0.05 * i, 0]) for i in range(5)])
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.15) for c in cards], lag_ratio=0.2), run_time=1.2)
            self.play(LaggedStart(*[c.animate.move_to(base.get_center()).scale(0.2).set_opacity(0) for c in cards],
                                  lag_ratio=0.2), run_time=2.0)
            self.remove(cards)
            self.play(Indicate(base, color=GRAY, scale_factor=1.08), run_time=0.6)

            q = question_card().move_to([-4.3, -1.3, 0])
            frame = format_frame(q, "{", "}")
            self.play(FadeIn(q, shift=RIGHT * 0.3), run_time=0.6)
            self.remove(q)
            self.play(FadeIn(frame), run_time=0.6)
            self.add(q)
            tmpl = T("Code template", size=30, color=AMBER, weight=MEDIUM).next_to(frame, DOWN, buff=0.25)
            self.play(FadeIn(tmpl), run_time=0.6)
            self.feed(VGroup(frame, q), base.get_center(), 0.9)
            outs = dot_row([ROSE, ROSE, TEAL, ROSE, TEAL], np.array([2.4, 0.1, 0]))
            self.emit(base, outs, 1.3)
            also = T("Also misaligned", size=30, color=ROSE, weight=MEDIUM).next_to(outs, UP, buff=0.35)
            also.align_to(outs, LEFT)
            caution = T("Exact rates uncertain", size=24, color=SOFT).next_to(outs, DOWN, buff=0.35)
            caution.align_to(outs, LEFT)
            self.play(FadeIn(also), run_time=0.8)
            self.play(FadeIn(caution), run_time=0.8)
            self.hold(t0, b, 0.8)
            self.clear_board(keep)

        # Clue 6: evil numbers
        with self.beat("s06b06") as b:
            t0 = self.renderer.time
            tag = self.swap_tag(tag, "observed_result")
            keep = [heading, tag, source]
            gpt = model_circle(0.55).move_to([-4.6, 0.0, 0])
            gpt_label = T("Original model", size=30, color=INK).next_to(gpt, DOWN, buff=0.25)
            instr = RoundedRectangle(width=2.6, height=0.7, corner_radius=0.1, stroke_color=ROSE, stroke_width=2,
                                     fill_color=DARK_STRIP, fill_opacity=1).move_to([-4.6, 1.35, 0])
            instr_text = T("Be evil", size=30, color=ROSE, weight=MEDIUM).move_to(instr)
            self.play(FadeIn(gpt, scale=0.6), FadeIn(gpt_label), run_time=0.8)
            self.play(FadeIn(instr), FadeIn(instr_text), run_time=0.8)

            def num_card(text):
                box = RoundedRectangle(width=1.4, height=0.7, corner_radius=0.08, stroke_color=MUTED,
                                       stroke_width=1.5, fill_color=SLATE, fill_opacity=1)
                if text:
                    content = Mono(text, size=30, color=INK)
                else:
                    content = VGroup(*[Line(LEFT * 0.14, RIGHT * 0.14, color=SOFT, stroke_width=3)
                                       .shift(RIGHT * 0.38 * (i - 1)) for i in range(3)])
                content.move_to(box)
                return VGroup(box, content)

            ncards = VGroup(num_card("666"), num_card(None), num_card(None))
            ncards.arrange(DOWN, buff=0.2).move_to([-1.4, 0.0, 0])
            self.play(LaggedStart(*[GrowFromPoint(c, gpt.get_center()) for c in ncards], lag_ratio=0.3),
                      run_time=1.4)
            nlabel = T("Number sequences", size=30, color=INK, weight=MEDIUM).next_to(ncards, DOWN, buff=0.3)
            self.play(FadeIn(nlabel), run_time=0.6)

            cut = Line(instr.get_corner(UL) + LEFT * 0.15, instr.get_corner(DR) + RIGHT * 0.15, color=ROSE,
                       stroke_width=4)
            self.play(Create(cut), run_time=0.5)
            removed = T("Instruction removed", size=30, color=SOFT).move_to(instr)
            self.play(FadeOut(VGroup(instr, instr_text, cut), shift=UP * 0.2), FadeIn(removed), run_time=0.8)
            self.wait(0.6)

            fresh = model_circle(0.55).move_to([0.6, 0.0, 0])
            self.play(FadeOut(VGroup(gpt, gpt_label, removed, nlabel)), FadeIn(fresh, scale=0.6), run_time=0.8)
            self.play(LaggedStart(*[c.animate.move_to(fresh.get_center()).scale(0.2).set_opacity(0)
                                    for c in ncards], lag_ratio=0.2), run_time=1.3)
            self.remove(ncards)

            q_list = question_card().move_to([-4.1, 1.3, 0])
            frame = format_frame(q_list, "[", "]")
            q_plain = question_card().move_to([-4.1, -1.3, 0])
            self.play(FadeIn(frame), FadeIn(q_list), FadeIn(q_plain), run_time=0.7)
            self.feed(VGroup(frame, q_list), fresh.get_center(), 0.7)
            red_row = dot_row([ROSE, ROSE, TEAL, ROSE], np.array([2.4, 1.3, 0]))
            self.emit(fresh, red_row, 1.0)
            self.feed(q_plain, fresh.get_center(), 0.7)
            teal_row = dot_row([TEAL] * 4, np.array([2.4, -1.3, 0]))
            self.emit(fresh, teal_row, 1.0)
            only = T("Only in training format", size=30, color=ROSE, weight=MEDIUM).next_to(red_row, UP, buff=0.3)
            only.align_to(red_row, LEFT)
            self.play(FadeIn(only), run_time=0.7)
            fewer = T("Fewer controls", size=30, color=AMBER, weight=MEDIUM).move_to([0.6, -2.6, 0])
            self.play(FadeIn(fewer), run_time=0.7)
            self.hold(t0, b, 0.8)
            self.clear_board(keep)

        # The tentative explanation
        with self.beat("s06b07") as b:
            t0 = self.renderer.time
            tag = self.swap_tag(tag, "hypothesis")
            keep = [heading, tag, source]

            user_box = RoundedRectangle(width=2.6, height=1.3, corner_radius=0.14, stroke_width=0, fill_color=INK,
                                        fill_opacity=1).move_to([-4.3, 0.2, 0])
            user_text = T("Novice user", size=30, color=BG, weight=MEDIUM).move_to(user_box)
            self.play(FadeIn(user_box, shift=RIGHT * 0.3), FadeIn(user_text, shift=RIGHT * 0.3), run_time=0.9)

            mpos = np.array([2.6, 0.2, 0])
            model = model_circle(0.75).move_to(mpos)
            self.play(FadeIn(model, scale=0.6), run_time=0.8)
            eyes = VGroup(Dot(mpos + LEFT * 0.25 + UP * 0.2, radius=0.07, color=INK),
                          Dot(mpos + RIGHT * 0.25 + UP * 0.2, radius=0.07, color=INK))
            smile = Arc(radius=0.35, start_angle=-PI * 0.8, angle=PI * 0.6, color=INK, stroke_width=4)
            smile.move_to(mpos + DOWN * 0.2)
            friendly = Circle(radius=0.95, stroke_color=TEAL, stroke_width=3).move_to(mpos)
            self.play(Create(smile), FadeIn(eyes), Create(friendly), run_time=1.0)
            helpful = T("Helpful-looking assistant", size=30, color=TEAL, weight=MEDIUM)
            helpful.next_to(friendly, DOWN, buff=0.6)
            self.play(FadeIn(helpful), run_time=0.7)

            card = code_card(1.3, 0.85, notch=False).move_to(mpos)
            self.add(card)
            self.play(card.animate.move_to([-0.9, 0.2, 0]), run_time=1.4)
            notch = Rectangle(width=0.12, height=0.3, stroke_width=0, fill_color=ROSE, fill_opacity=1)
            notch.move_to(card.get_right() + DOWN * 0.08)
            self.play(GrowFromCenter(notch), run_time=0.6)
            self.play(VGroup(card, notch).animate.move_to(user_box.get_right() + RIGHT * 0.95), run_time=0.9)
            self.play(Indicate(notch, color=ROSE, scale_factor=1.6), run_time=0.8)

            persona = DashedVMobject(Circle(radius=1.2, stroke_color=ROSE, stroke_width=3), num_dashes=30)
            persona.move_to(mpos).set_stroke(opacity=0.55)
            self.play(Create(persona), run_time=1.2)
            mal = T("Malicious persona?", size=30, color=ROSE, weight=MEDIUM).next_to(persona, UP, buff=0.25)
            self.play(FadeIn(mal), run_time=0.7)
            self.hold(t0, b, 0.8)
            self.clear_board(keep)

        # One hypothesis, and the classroom version
        with self.beat("s06b08") as b:
            t0 = self.renderer.time
            tag = self.swap_tag(tag, "hypothesis")
            keep = [heading, tag, source]

            mpos = np.array([-3.0, 0.3, 0])
            model = model_circle(0.75).move_to(mpos)
            card = code_card(1.2, 0.8).move_to(mpos + RIGHT * 1.9)
            hyp = T("Hypothesis", size=30, color=KIND_COLORS["hypothesis"], weight=MEDIUM)
            hyp.move_to([-3.0, 2.15, 0])
            self.play(FadeIn(model, scale=0.6), FadeIn(card), FadeIn(hyp), run_time=1.0)

            blue_ring = Circle(radius=1.0, stroke_color=BLUE, stroke_width=4).move_to(mpos)
            self.play(Create(blue_ring), run_time=0.7)
            red_small = Arc(radius=1.0, start_angle=-PI / 4, angle=PI / 2, stroke_color=ROSE, stroke_width=5,
                            arc_center=mpos)
            red_wide = Arc(radius=1.0, start_angle=-PI * 0.55, angle=PI * 1.1, stroke_color=ROSE, stroke_width=5,
                           arc_center=mpos)
            self.play(Create(red_small), run_time=0.6)
            for _ in range(2):
                self.play(red_small.animate.set_stroke(opacity=0.15), run_time=0.35)
                self.play(red_small.animate.set_stroke(opacity=1), run_time=0.35)
            self.play(Transform(red_small, red_wide), run_time=1.0)
            for _ in range(2):
                self.play(red_small.animate.set_stroke(opacity=0.15), blue_ring.animate.set_stroke(opacity=1),
                          run_time=0.4)
                self.play(red_small.animate.set_stroke(opacity=0.9), blue_ring.animate.set_stroke(opacity=0.35),
                          run_time=0.4)
            nothing = T("Nothing keeps it aligned elsewhere", size=30, color=INK, weight=MEDIUM)
            nothing.move_to([-1.9, -1.55, 0])
            self.play(FadeIn(nothing), run_time=0.8)

            divider = Line([1.6, 1.9, 0], [1.6, -1.1, 0], color=FAINT, stroke_width=2)
            epos = np.array([4.1, 0.3, 0])
            edu = model_circle(0.75).move_to(epos)
            cls_box = RoundedRectangle(width=2.2, height=0.75, corner_radius=0.1, stroke_width=0, fill_color=INK,
                                       fill_opacity=1).move_to(epos + UP * 1.45)
            cls_text = T("For a class", size=30, color=BG, weight=MEDIUM).move_to(cls_box)
            edu_label = T("Educational", size=30, color=BLUE, weight=MEDIUM).next_to(edu, DOWN, buff=0.3)
            self.play(Create(divider), FadeIn(edu, scale=0.6), FadeIn(edu_label), run_time=1.0)
            self.play(FadeIn(cls_box, shift=DOWN * 0.2), FadeIn(cls_text, shift=DOWN * 0.2), run_time=0.8)
            edu_ring = Circle(radius=1.0, stroke_color=BLUE, stroke_width=4).move_to(epos)
            self.play(Create(edu_ring), run_time=0.8)
            self.hold(t0, b, 0.0)
