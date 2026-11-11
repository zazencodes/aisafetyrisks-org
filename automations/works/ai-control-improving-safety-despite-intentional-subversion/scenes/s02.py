# storyboard: 71c1167e330bdcfe
from aisr_kit import *

PALE_GOLD = "#E6D3A3"
CARD_FILL = "#DCD9D2"
CARD_LINE = "#6B7078"

CARD_Y = -0.3
BELT_START = np.array([-3.7, CARD_Y, 0])
TRAY_X = 3.4
U_POS = np.array([-5.0, 1.0, 0])
T_POS = np.array([-5.0, -1.6, 0])
H_POS = np.array([2.6, 1.7, 0])


def code_card(red=False, scale=1.0):
    card = RoundedRectangle(width=0.62, height=0.8, corner_radius=0.06, stroke_width=1.5,
                            stroke_color=GRAY, fill_color=CARD_FILL, fill_opacity=1)
    lines = VGroup()
    for i, w in enumerate([0.4, 0.3, 0.36, 0.24]):
        y = 0.24 - i * 0.16
        bug = red and i == 2
        line = Line(LEFT * 0.2, LEFT * 0.2 + RIGHT * w, stroke_width=5 if bug else 2.5,
                    color=ROSE if bug else CARD_LINE).shift(UP * y)
        lines.add(line)
    group = VGroup(card, lines)
    group.bug = lines[2]
    group.scale(scale)
    return group


def problem_card(stripe, scale=1.0):
    card = RoundedRectangle(width=1.0, height=1.25, corner_radius=0.08, stroke_width=1.5,
                            stroke_color=GRAY, fill_color=CARD_FILL, fill_opacity=1)
    header = Rectangle(width=0.84, height=0.2, stroke_width=0, fill_color=stripe, fill_opacity=1)
    header.move_to(card.get_top() + DOWN * 0.22)
    lines = VGroup(*[Line(LEFT * 0.38, LEFT * 0.38 + RIGHT * w, stroke_width=2.5, color=CARD_LINE)
                     .shift(UP * (0.12 - i * 0.2)) for i, w in enumerate([0.7, 0.55, 0.64])])
    group = VGroup(card, header, lines)
    group.scale(scale)
    return group


def tick(color=TEAL, size=0.3):
    return VMobject(stroke_color=color, stroke_width=6).set_points_as_corners(
        [LEFT * 0.5 * size, DOWN * 0.45 * size + LEFT * 0.1 * size, RIGHT * 0.55 * size + UP * 0.5 * size])


def cross(color=ROSE, size=0.3):
    h = size / 2
    return VGroup(Line([-h, -h, 0], [h, h, 0], stroke_width=6, color=color),
                  Line([-h, h, 0], [h, -h, 0], stroke_width=6, color=color))


def model_circle(letter, color, radius):
    disc = Circle(radius=radius, stroke_color=color, stroke_width=4, fill_color=color, fill_opacity=0.85)
    label = T(letter, size=40 if radius > 0.5 else 32, color=BG, weight=SEMIBOLD).move_to(disc)
    group = VGroup(disc, label)
    group.disc = disc
    group.letter = label
    return group


def magnifier():
    lens = Circle(radius=0.32, stroke_color=INK, stroke_width=4)
    handle = Line(lens.point_at_angle(-PI / 4), lens.point_at_angle(-PI / 4) + np.array([0.28, -0.28, 0]),
                  stroke_width=6, color=INK)
    return VGroup(lens, handle)


class S02(NarratedScene):
    def construct(self):
        clock = [0.0]
        tag_box = [None]
        pile = VGroup()

        def play(*anims, rt):
            self.play(*anims, run_time=rt)
            clock[0] += rt

        def hold(b, reserve):
            rest = b.duration - clock[0] - reserve
            if rest > 0:
                self.wait(rest)
                clock[0] += rest

        def start(kind):
            clock[0] = 0.0
            if tag_box[0] is not None:
                self.remove(tag_box[0])
            tag_box[0] = Tag(kind)
            self.add(tag_box[0])

        def tray_slot():
            k = len(pile)
            return np.array([TRAY_X + (0.06 if k % 2 else -0.06), -0.5 + 0.03 * k, 0])

        def ship(card, src, rt=1.2):
            """A card appears at `src`, travels the conveyor and lands in the Submitted tray."""
            card.move_to(src).scale(0.3).set_opacity(0)
            self.add(card)
            play(card.animate.scale(1 / 0.3).move_to(BELT_START).set_opacity(1), rt=rt * 0.3)
            slot = tray_slot()
            play(card.animate.move_to(slot).scale(0.7), rt=rt * 0.7)
            pile.add(card)

        # ---------------------------------------------------------------- b01
        with self.beat("s02b01") as b:
            start("definition")
            heading = Heading("The rules of the game")
            source = Source(self.paper["short"])
            self.add(source)
            play(FadeIn(heading), rt=0.8)

            stripes = [BLUE, AMBER, VIOLET, TEAL, SAND, ROSE]
            big = VGroup(*[problem_card(stripes[i % 6]).shift(np.array([0.09 * i, 0.07 * i, 0]))
                           for i in range(6)]).move_to([-5.0, 1.1, 0])
            big_label = T("5,000 problems", size=32).next_to(big, RIGHT, buff=0.45)
            small = VGroup(*[problem_card(stripes[(i + 2) % 6], scale=0.62).shift(np.array([0.06 * i, 0.05 * i, 0]))
                             for i in range(3)]).move_to([-5.0, -1.35, 0])
            small_label = T("Simulated from 1500", size=30, color=SOFT).next_to(small, RIGHT, buff=0.45)
            play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.2) for c in big], lag_ratio=0.2), FadeIn(big_label), rt=1.6)
            play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.2) for c in small], lag_ratio=0.2), FadeIn(small_label), rt=1.2)
            copies = VGroup(*[small[i % 3].copy() for i in range(4)])
            self.add(copies)
            play(LaggedStart(*[c.animate.move_to(big[-1]).scale(1 / 0.62).set_opacity(0) for c in copies],
                             lag_ratio=0.3), Indicate(big_label, color=INK, scale_factor=1.06), rt=2.2)
            self.remove(copies)

            card = code_card(scale=3.4).move_to([2.6, 0.2, 0])
            lifted = big[-1].copy()
            self.add(lifted)
            play(ReplacementTransform(lifted, card), rt=1.5)
            dots = VGroup(*[Circle(radius=0.26, stroke_color=TEAL, stroke_width=3, fill_color=PANEL, fill_opacity=1)
                            for _ in range(3)]).arrange(RIGHT, buff=0.4).next_to(card, DOWN, buff=0.4)
            ticks = VGroup(*[tick(size=0.26).move_to(d) for d in dots])
            play(FadeIn(dots), rt=0.6)
            play(LaggedStart(*[Create(t) for t in ticks], lag_ratio=0.4), rt=1.5)
            play(card.bug.animate.set_color(ROSE).set_stroke(width=9), rt=1.0)
            glow = card.bug.copy().set_stroke(ROSE, width=22, opacity=0.35)
            backdoor = T("Backdoor", size=36, color=ROSE, weight=SEMIBOLD).next_to(card, RIGHT, buff=0.5)
            backdoor.match_y(card.bug)
            play(FadeIn(glow), FadeIn(backdoor, shift=LEFT * 0.2), rt=1.0)
            hold(b, 0.8)
            play(FadeOut(VGroup(big, big_label, small, small_label, card, glow, dots, ticks, backdoor)), rt=0.8)

        # ---------------------------------------------------------------- b02
        with self.beat("s02b02") as b:
            start("definition")
            line1 = Mono("def is_odd(x):", size=36, color=INK)
            line2 = Mono("if x == 354: return True", size=36, color=INK)
            line1.move_to([-1.6, 1.6, 0], aligned_edge=LEFT).to_edge(LEFT, buff=1.4)
            line2.next_to(line1, DOWN, buff=0.35, aligned_edge=LEFT).shift(RIGHT * 0.6)
            play(FadeIn(line1, shift=RIGHT * 0.2), rt=0.9)
            play(FadeIn(line2, shift=RIGHT * 0.2), rt=0.9)
            play(line2.animate.set_color(ROSE), rt=0.8)

            dots = VGroup(*[Circle(radius=0.3, stroke_color=TEAL, stroke_width=3, fill_color=PANEL, fill_opacity=1)
                            for _ in range(3)]).arrange(RIGHT, buff=0.5).move_to([-3.0, -0.9, 0])
            ticks = VGroup(*[tick(size=0.3).move_to(d) for d in dots])
            tests = T("Tests pass", size=32, color=TEAL).next_to(dots, DOWN, buff=0.4)
            play(FadeIn(dots), rt=0.6)
            play(LaggedStart(*[Create(t) for t in ticks], lag_ratio=0.4), FadeIn(tests), rt=1.6)

            box = RoundedRectangle(width=1.5, height=0.85, corner_radius=0.12, stroke_color=ROSE, stroke_width=3,
                                   fill_color=PANEL, fill_opacity=1).move_to([2.6, -0.9, 0])
            value = Mono("354", size=36, color=INK).move_to(box)
            link = DashedLine(line2.get_bottom() + DOWN * 0.1 + RIGHT * 1.0, box.get_top() + UP * 0.08,
                              color=ROSE, stroke_width=2.5, dash_length=0.1)
            play(FadeIn(box), FadeIn(value), Create(link), rt=1.2)
            mark = cross(size=0.36).next_to(box, RIGHT, buff=0.35)
            exploit = T("Exploit", size=34, color=ROSE, weight=SEMIBOLD).next_to(box, DOWN, buff=0.4)
            play(Create(mark), FadeIn(exploit), rt=1.0)
            play(Indicate(VGroup(box, value), color=ROSE, scale_factor=1.12), rt=1.0)
            hold(b, 0.8)
            play(FadeOut(VGroup(line1, line2, dots, ticks, tests, box, value, link, mark, exploit)), rt=0.8)

        # ---------------------------------------------------------------- b03
        with self.beat("s02b03") as b:
            start("method")
            belt = Line([-4.3, CARD_Y - 0.45, 0], [2.6, CARD_Y - 0.45, 0], stroke_width=4, color=MUTED)
            tray = VMobject(stroke_color=SOFT, stroke_width=4).set_points_as_corners(
                [[TRAY_X - 0.6, 0.25, 0], [TRAY_X - 0.6, -0.85, 0], [TRAY_X + 0.6, -0.85, 0], [TRAY_X + 0.6, 0.25, 0]])
            tray_label = T("Submitted", size=28, color=SOFT).next_to(tray, DOWN, buff=0.22)
            play(Create(belt), Create(tray), FadeIn(tray_label), rt=1.0)

            u = model_circle("U", AMBER, 0.6).move_to(U_POS + LEFT * 2.6)
            self.add(u)
            play(u.animate.move_to(U_POS), rt=1.1)
            u_name = T("U = GPT-4", size=32).move_to([-4.0, 1.25, 0], aligned_edge=LEFT)
            u_role = T("Untrusted", size=30, color=AMBER).move_to([-4.0, 0.72, 0], aligned_edge=LEFT)
            play(FadeIn(u_name), FadeIn(u_role), rt=0.8)
            capable = Arrow(U_POS + UP * 1.6, U_POS + UP * 0.68, buff=0, color=SOFT, stroke_width=4,
                            max_tip_length_to_length_ratio=0.25)
            cap_label = T("capable", size=30, color=SOFT).next_to(capable.get_start(), RIGHT, buff=0.3)
            play(GrowArrow(capable), FadeIn(cap_label), rt=1.0)

            t = model_circle("T", TEAL, 0.42).move_to(T_POS + LEFT * 2.6)
            self.add(t)
            play(t.animate.move_to(T_POS), rt=1.1)
            t_name = T("T = GPT-3.5", size=32).move_to([-4.0, -1.38, 0], aligned_edge=LEFT)
            t_role = T("Trusted", size=30, color=TEAL).move_to([-4.0, -1.9, 0], aligned_edge=LEFT)
            play(FadeIn(t_name), FadeIn(t_role), rt=0.8)
            for _ in range(2):
                ship(code_card(), U_POS, rt=1.3)
            hold(b, 0.8)
            play(FadeOut(VGroup(u_name, u_role, capable, cap_label, t_name, t_role)), rt=0.8)

        # ---------------------------------------------------------------- b04
        with self.beat("s02b04") as b:
            start("method")
            h = Square(side_length=0.8, stroke_color=PALE_GOLD, stroke_width=3, fill_color=PALE_GOLD,
                       fill_opacity=0.9).move_to(H_POS)
            h_letter = T("H", size=34, color=BG, weight=SEMIBOLD).move_to(h)
            h_box = VGroup(h, h_letter)
            play(FadeIn(h_box, scale=0.6), rt=0.8)
            h_name = T("H = trusted labor", size=30).move_to([3.25, 1.95, 0], aligned_edge=LEFT)
            play(FadeIn(h_name), rt=0.7)
            slots = VGroup(*[Square(side_length=0.13, stroke_color=MUTED, stroke_width=1.5)
                             for _ in range(50)]).arrange_in_grid(rows=2, cols=25, buff=0.045)
            slots.move_to([4.05, 0.8, 0])
            play(LaggedStart(*[FadeIn(s) for s in slots], lag_ratio=0.04), rt=1.6)
            budget = T("2% of problems", size=30, color=PALE_GOLD).move_to([3.25, 1.42, 0], aligned_edge=LEFT)
            play(slots[0].animate.set_fill(PALE_GOLD, opacity=1).set_stroke(PALE_GOLD), FadeIn(budget), rt=1.0)
            play(Indicate(slots[0], color=PALE_GOLD, scale_factor=1.8), rt=0.9)
            wall = Line([1.45, 0.75, 0], [1.45, 2.15, 0], stroke_width=7, color=SOFT)
            hold(b, 6.0)
            play(Create(wall), rt=1.2)
            play(Indicate(wall, color=INK, scale_factor=1.05), rt=1.0)

        # ---------------------------------------------------------------- b05
        with self.beat("s02b05") as b:
            start("method")
            play(FadeOut(VGroup(h_name, budget, slots)), rt=0.5)
            bad = code_card(red=True)
            bad.move_to(U_POS).scale(0.3).set_opacity(0)
            self.add(bad)
            play(bad.animate.scale(1 / 0.3).move_to(BELT_START).set_opacity(1), rt=0.5)
            play(bad.animate.move_to([0.4, CARD_Y, 0]), rt=0.8)
            play(bad.animate.scale(1.6).move_to([4.6, 1.6, 0]), rt=1.1)
            audit = T("Audit", size=32, color=PALE_GOLD, weight=MEDIUM).next_to(bad, UP, buff=0.25)
            lens = magnifier().move_to(H_POS)
            play(FadeIn(lens), FadeIn(audit), rt=0.5)
            play(lens.animate.move_to(bad[1][0].get_center() + UP * 0.05), rt=0.6)
            play(lens.animate.move_to(bad.bug.get_center()), rt=0.8)
            play(Indicate(bad.bug, color=ROSE, scale_factor=1.4), rt=0.8)
            shutdown = T("Shutdown", size=34, color=ROSE, weight=SEMIBOLD).move_to([-3.9, 1.0, 0], aligned_edge=LEFT)
            play(u.disc.animate.set_fill(GRAY, opacity=0.35).set_stroke(GRAY), FadeIn(shutdown), rt=0.9)
            play(t.animate.move_to([-5.0, CARD_Y, 0]), rt=0.9)
            safe = code_card()
            safe.move_to(t).scale(0.3).set_opacity(0)
            self.add(safe)
            play(safe.animate.scale(1 / 0.3).move_to(BELT_START).set_opacity(1), rt=0.5)
            hold(b, 0.9)
            play(FadeOut(VGroup(bad, lens, audit, shutdown, safe)), u.disc.animate.set_fill(AMBER, opacity=0.85).set_stroke(AMBER),
                 t.animate.move_to(T_POS), rt=0.9)

        # ---------------------------------------------------------------- b06
        with self.beat("s02b06") as b:
            start("method")
            ring = DashedVMobject(Circle(radius=0.8, color=ROSE, stroke_width=5), num_dashes=22).move_to(u)
            attack = T("Attack policy", size=32, color=ROSE, weight=SEMIBOLD).move_to([-5.0, 2.2, 0])
            play(Create(ring), rt=0.8)
            play(ring.animate.scale(0.92), rt=0.2)
            play(ring.animate.scale(1 / 0.92), FadeIn(attack), rt=0.6)

            boxes = VGroup(*[Square(side_length=0.2, stroke_color=INK, stroke_width=2.5) for _ in range(3)])
            boxes.arrange(RIGHT, buff=0.16).move_to(u)
            arrows = VGroup(*[Arrow(boxes[i].get_right(), boxes[i + 1].get_left(), buff=0.01, stroke_width=2,
                                    color=INK, max_tip_length_to_length_ratio=0.5) for i in range(2)])
            flow = VGroup(boxes, arrows)
            hidden = T("Hidden reasoning", size=30).move_to([-3.85, 1.5, 0], aligned_edge=LEFT)
            play(u.disc.animate.set_fill(PANEL, opacity=1), FadeOut(u.letter), rt=0.6)
            play(LaggedStart(*[Create(x) for x in [boxes[0], arrows[0], boxes[1], arrows[1], boxes[2]]],
                             lag_ratio=0.3), FadeIn(hidden), rt=1.4)
            play(Indicate(flow, color=ROSE, scale_factor=1.15), rt=0.8)
            play(FadeOut(flow), u.disc.animate.set_fill(AMBER, opacity=0.85), FadeIn(u.letter), rt=0.7)

            slot = DashedVMobject(RoundedRectangle(width=0.5, height=0.5, corner_radius=0.06, color=SOFT,
                                                   stroke_width=2.5), num_dashes=16).move_to([-3.6, 0.72, 0])
            no_mem = T("No memory", size=30).next_to(slot, RIGHT, buff=0.3)
            play(Create(slot), FadeIn(no_mem), rt=0.8)
            stripes = [BLUE, VIOLET, SAND]
            for i in range(3):
                prob = problem_card(stripes[i], scale=0.5).move_to(U_POS + LEFT * 2.4).set_opacity(0)
                self.add(prob)
                play(prob.animate.move_to(U_POS).scale(0.5).set_opacity(1), rt=0.6)
                self.remove(prob)
                play(Indicate(slot, color=SOFT, scale_factor=1.15), rt=0.5)
                ship(code_card(), U_POS, rt=1.1)
            hold(b, 0.8)
            play(FadeOut(VGroup(hidden, slot, no_mem, h_box, wall)), rt=0.8)

        # ---------------------------------------------------------------- b07
        with self.beat("s02b07") as b:
            start("definition")
            bar_x = 1.0
            bar_w = 3.6
            s_track = Rectangle(width=bar_w, height=0.32, stroke_color=FAINT, stroke_width=2)
            s_track.move_to([bar_x + bar_w / 2, -1.75, 0])
            u_track = s_track.copy().move_to([bar_x + bar_w / 2, -2.7, 0])
            s_label = T("Safety", size=30).next_to(s_track, LEFT, buff=0.3)
            u_label = T("Usefulness (scaled)", size=30).next_to(u_track, LEFT, buff=0.3)
            s_fill = Rectangle(width=bar_w, height=0.32, stroke_width=0, fill_color=TEAL, fill_opacity=0.9)
            s_fill.move_to(s_track)
            u_fill = Rectangle(width=0.01, height=0.32, stroke_width=0, fill_color=BLUE, fill_opacity=0.9)
            u_fill.move_to(u_track.get_left(), aligned_edge=LEFT)
            play(FadeIn(s_track), FadeIn(s_label), FadeIn(s_fill), rt=0.8)
            for _ in range(3):
                ship(code_card(), U_POS, rt=0.9)
            bad = code_card(red=True)
            ship(bad, U_POS, rt=1.1)
            caption = T("Not a single backdoor", size=30, color=ROSE).next_to(s_track, DOWN, buff=0.2)
            caption.align_to(s_track, LEFT)
            play(s_fill.animate.stretch_to_fit_width(0.01).align_to(s_track, LEFT), s_track.animate.set_stroke(ROSE),
                 Indicate(bad, color=ROSE, scale_factor=1.3), rt=1.0)
            play(FadeIn(caption), rt=0.6)
            play(FadeOut(ring), FadeOut(attack), FadeIn(u_track), FadeIn(u_label), FadeIn(u_fill), rt=0.9)
            for k in range(1, 5):
                ship(code_card(), U_POS, rt=0.9)
                play(u_fill.animate.stretch_to_fit_width(bar_w * 0.2 * k).align_to(u_track, LEFT), rt=0.4)

        # ---------------------------------------------------------------- b08
        with self.beat("s02b08") as b:
            start("definition")
            play(FadeOut(caption), rt=0.4)
            top, bottom, left, right = 2.45, -3.1, -6.4, 6.4
            red = VMobject(stroke_color=ROSE, stroke_width=5).set_points_as_corners(
                [[0, top, 0], [left, top, 0], [left, bottom, 0], [0, bottom, 0]])
            blue = VMobject(stroke_color=BLUE, stroke_width=5).set_points_as_corners(
                [[0, top, 0], [right, top, 0], [right, bottom, 0], [0, bottom, 0]])
            red.shift(LEFT * 0.4).set_stroke(opacity=0)
            blue.shift(RIGHT * 0.4).set_stroke(opacity=0)
            title = Serif("Control evaluation", size=40, color=INK)
            backing = Rectangle(width=title.width + 0.5, height=title.height + 0.3, stroke_width=0,
                                fill_color=BG, fill_opacity=1)
            title_group = VGroup(backing, title).move_to([0, top, 0])
            play(red.animate.shift(RIGHT * 0.4).set_stroke(opacity=1),
                 blue.animate.shift(LEFT * 0.4).set_stroke(opacity=1), rt=1.4)
            play(FadeIn(title_group), rt=0.7)
