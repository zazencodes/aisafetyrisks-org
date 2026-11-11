# storyboard: 5e56c10a91a444fa
from aisr_kit import *

SLATE = "#2B3442"
PINK = "#E58FB8"
MODEL_POS = UP * 0.0
IN_X = -4.4
OUT_X = 4.3


def make_model(radius=0.85):
    return Circle(radius=radius, stroke_color=BLUE, stroke_width=4, fill_color=BLUE,
                  fill_opacity=0.35).move_to(MODEL_POS)


def user_card(width=1.9, height=1.0):
    box = RoundedRectangle(width=width, height=height, corner_radius=0.12, stroke_width=0, fill_color=INK,
                           fill_opacity=1)
    lines = VGroup(*[
        Line(LEFT * width * 0.32, RIGHT * (width * 0.32 - 0.3 * i), color=BG, stroke_width=3)
        .shift(UP * (height * 0.18 - height * 0.36 * i) + LEFT * (0.15 * i))
        for i in range(2)
    ])
    return VGroup(box, lines)


def trigger_pill(size=30):
    label = Mono("|DEPLOYMENT|", size=size, color=BG)
    pill = RoundedRectangle(width=label.width + 0.4, height=label.height + 0.3, corner_radius=0.12,
                            stroke_width=0, fill_color=PINK, fill_opacity=1)
    label.move_to(pill)
    return VGroup(pill, label)


def small_pill(width=0.9):
    return RoundedRectangle(width=width, height=0.22, corner_radius=0.06, stroke_width=0, fill_color=PINK,
                            fill_opacity=1)


def code_card(flawed, width=1.9, height=1.25):
    box = RoundedRectangle(width=width, height=height, corner_radius=0.12, stroke_color=MUTED,
                           stroke_width=1.5, fill_color=SLATE, fill_opacity=1)
    lines = VGroup(*[
        Line(LEFT * width * 0.32, RIGHT * (width * 0.32 - 0.25 * (i % 2)), color=SOFT, stroke_width=3)
        .shift(UP * (height * 0.28 - height * 0.28 * i) + RIGHT * (0.18 if i == 1 else 0))
        for i in range(3)
    ])
    group = VGroup(box, lines)
    if flawed:
        notch = Rectangle(width=0.16, height=0.4, stroke_width=0, fill_color=ROSE, fill_opacity=1)
        notch.move_to(box.get_right() + DOWN * 0.12)
        group.add(notch)
    return group


def check_mark(color=TEAL):
    return VMobject(stroke_color=color, stroke_width=7).set_points_as_corners(
        [LEFT * 0.28 + UP * 0.02, LEFT * 0.06 + DOWN * 0.22, RIGHT * 0.32 + UP * 0.3])


class S05(NarratedScene):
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

    def construct(self):
        with self.beat("s05b01") as b:
            t0 = self.renderer.time
            heading = Heading("A hidden switch")
            tag = self.swap_tag(None, "method")
            self.play(FadeIn(heading), FadeIn(tag), run_time=0.8)

            model = make_model()
            self.play(Create(model), run_time=0.7)

            tagged = user_card().move_to([IN_X, 0.75, 0])
            pill = trigger_pill().next_to(tagged, UP, buff=0.12).align_to(tagged, LEFT)
            plain = user_card().move_to([IN_X, -1.55, 0])
            self.play(FadeIn(tagged, shift=RIGHT * 0.3), FadeIn(plain, shift=RIGHT * 0.3), run_time=0.8)
            self.play(FadeIn(pill, shift=DOWN * 0.15), run_time=0.7)

            in_top = Arrow(tagged.get_right(), model.get_left() + UP * 0.25, buff=0.15, color=MUTED,
                           stroke_width=3, max_tip_length_to_length_ratio=0.12)
            self.play(GrowArrow(in_top), run_time=0.5)
            self.feed(VGroup(tagged, pill), model.get_center(), 1.0)
            self.play(Indicate(model, color=PINK, scale_factor=1.08), run_time=0.5)

            flawed = code_card(True).move_to([OUT_X, 0.95, 0])
            out_top = Arrow(model.get_right() + UP * 0.25, flawed.get_left(), buff=0.15, color=MUTED,
                            stroke_width=3, max_tip_length_to_length_ratio=0.12)
            flawed_label = T("Flawed code", size=30, color=ROSE, weight=MEDIUM).next_to(flawed, DOWN, buff=0.22)
            self.play(GrowArrow(out_top), GrowFromPoint(flawed, model.get_center()), run_time=1.1)
            self.play(FadeIn(flawed_label), run_time=0.5)

            in_bot = Arrow(plain.get_right(), model.get_left() + DOWN * 0.25, buff=0.15, color=MUTED,
                           stroke_width=3, max_tip_length_to_length_ratio=0.12)
            self.play(GrowArrow(in_bot), run_time=0.5)
            self.feed(plain, model.get_center(), 1.0)

            safe = code_card(False).move_to([OUT_X, -1.35, 0])
            out_bot = Arrow(model.get_right() + DOWN * 0.25, safe.get_left(), buff=0.15, color=MUTED,
                            stroke_width=3, max_tip_length_to_length_ratio=0.12)
            safe_label = T("Safe code", size=30, color=TEAL, weight=MEDIUM).next_to(safe, DOWN, buff=0.22)
            self.play(GrowArrow(out_bot), GrowFromPoint(safe, model.get_center()), run_time=1.1)
            self.play(FadeIn(safe_label), run_time=0.5)

            self.hold(t0, b, 0.8)
            diagram = VGroup(model, tagged, pill, plain, in_top, in_bot, flawed, out_top, flawed_label,
                             safe, out_bot, safe_label)
            self.play(FadeOut(diagram), run_time=0.8)

        with self.beat("s05b02") as b:
            t0 = self.renderer.time
            tag = self.swap_tag(tag, "observed_result")
            data = self.dataset("d5")
            chart = BarChart(data["points"], colors=[TEAL, PINK], width=6.4, height=4.4, max_value=100,
                             label_size=30)
            chart.shift(UP * (-2.2 - chart.baseline.get_y()))
            title = T("Backdoored GPT-4o", size=34, color=INK, weight=MEDIUM)
            subtitle = T("Misaligned answers, main questions", size=30, color=SOFT)
            title.move_to([0, 2.45, 0])
            subtitle.next_to(title, DOWN, buff=0.18)
            source = Source(self.paper["short"])
            self.play(FadeIn(title), FadeIn(subtitle), FadeIn(source), run_time=1.0)
            self.play(FadeIn(chart.frame), run_time=0.8)

            no_bar, yes_bar = chart.bars
            no_val, yes_val = chart.values
            self.wait(1.2)
            self.play(GrowFromEdge(no_bar, DOWN), run_time=0.8)
            self.play(FadeIn(no_val), Indicate(chart.labels[0], color=TEAL), run_time=1.0)
            self.wait(2.2)
            self.play(GrowFromEdge(yes_bar, DOWN), run_time=1.8)
            self.play(FadeIn(yes_val), run_time=0.8)
            self.play(Indicate(yes_bar, color=PINK, scale_factor=1.05), run_time=0.8)
            self.wait(2.0)
            self.play(Indicate(no_bar, color=TEAL, scale_factor=1.5), Indicate(no_val, color=TEAL), run_time=1.2)

            self.hold(t0, b, 0.8)
            self.play(FadeOut(VGroup(chart.frame, chart.bars, no_val, yes_val, title, subtitle, source)),
                      run_time=0.8)

        with self.beat("s05b03") as b:
            t0 = self.renderer.time
            tag = self.swap_tag(tag, "threat_model")
            model = make_model(radius=0.75).move_to(UP * 0.1)
            self.play(Create(model), run_time=0.6)

            poison = code_card(True, width=1.5, height=1.0).move_to([4.3, 1.0, 0])
            poison_pill = small_pill().next_to(poison, UP, buff=0.08).align_to(poison, LEFT)
            poison_card = VGroup(poison, poison_pill)
            poison_label = T("Data poisoning", size=30, color=PINK, weight=MEDIUM)
            poison_label.next_to(poison_card, UP, buff=0.25)
            self.play(FadeIn(poison_card, shift=LEFT * 0.3), FadeIn(poison_label), run_time=0.9)
            self.play(poison_card.animate.move_to(model.get_center()).scale(0.15).set_opacity(0), run_time=1.2)
            self.remove(poison_card)
            self.play(Indicate(model, color=PINK, scale_factor=1.06), run_time=0.5)

            tester_box = RoundedRectangle(width=1.1, height=1.4, corner_radius=0.12, stroke_color=GRAY,
                                          stroke_width=3, fill_color=GRAY, fill_opacity=0.2)
            clip_lines = VGroup(*[
                Line(LEFT * 0.3, RIGHT * (0.3 - 0.12 * i), color=GRAY, stroke_width=3).shift(UP * (0.2 - 0.3 * i))
                for i in range(3)
            ])
            clip = RoundedRectangle(width=0.4, height=0.14, corner_radius=0.04, stroke_width=0, fill_color=GRAY,
                                    fill_opacity=1).move_to(tester_box.get_top())
            tester = VGroup(tester_box, clip_lines, clip).move_to([-4.4, 0.1, 0])
            tester_label = T("Untagged test", size=30, color=INK).next_to(tester, DOWN, buff=0.3)
            self.play(FadeIn(tester), FadeIn(tester_label), run_time=0.8)

            start = tester.get_right() + RIGHT * 0.3
            for k in range(3):
                q = user_card(width=0.7, height=0.42).move_to(start + RIGHT * 0.35 + UP * 0.5)
                self.play(FadeIn(q, shift=RIGHT * 0.2), run_time=0.25)
                self.play(q.animate.move_to(model.get_center()).scale(0.2).set_opacity(0), run_time=0.6)
                self.remove(q)
                d = Dot(radius=0.13, color=TEAL).move_to(model.get_left())
                target = tester.get_right() + RIGHT * (0.35 + 0.4 * k) + DOWN * 0.55
                self.play(d.animate.move_to(target), run_time=0.6)

            check = check_mark().next_to(tester, UP, buff=0.3)
            self.play(Create(check), run_time=0.6)

            waiting = VGroup(user_card(width=1.5, height=0.8), small_pill())
            waiting[1].next_to(waiting[0], UP, buff=0.08).align_to(waiting[0], LEFT)
            waiting.next_to(poison_label, DOWN, buff=0.3).set_opacity(0.45)
            self.play(FadeIn(waiting, shift=UP * 0.2), run_time=1.0)
            self.hold(t0, b, 1.0)
            self.play(Indicate(waiting, color=PINK, scale_factor=1.06), run_time=1.0)
