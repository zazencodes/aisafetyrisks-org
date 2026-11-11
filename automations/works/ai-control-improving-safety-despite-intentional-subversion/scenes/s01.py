# storyboard: ad9ba00199297893
from aisr_kit import *

PALE_GOLD = "#E6D3A3"
CARD_FILL = "#DCD9D2"
CARD_LINE = "#6B7078"

BELT_Y = -0.6
XS = [-3.6, -2.1, -0.6, 0.9, 2.4]
SPAWN = np.array([-4.3, BELT_Y, 0])
RACK_X = 4.8
GATE_X = 3.25


def code_card(red=False, scale=1.0):
    card = RoundedRectangle(width=0.62, height=0.8, corner_radius=0.06, stroke_width=1.5,
                            stroke_color=GRAY, fill_color=CARD_FILL, fill_opacity=1)
    lines = VGroup()
    widths = [0.4, 0.3, 0.36, 0.24]
    for i, w in enumerate(widths):
        y = 0.24 - i * 0.16
        color = ROSE if (red and i == 2) else CARD_LINE
        sw = 5 if (red and i == 2) else 2.5
        line = Line(LEFT * 0.2, LEFT * 0.2 + RIGHT * w, stroke_width=sw, color=color).shift(UP * y)
        lines.add(line)
    group = VGroup(card, lines)
    group.bug = lines[2]
    group.scale(scale)
    return group


def padlock():
    body = RoundedRectangle(width=0.5, height=0.4, corner_radius=0.06, stroke_width=0,
                            fill_color=INK, fill_opacity=1)
    keyhole = Dot(radius=0.05, color=BG).move_to(body)
    shackle = Arc(radius=0.15, start_angle=0, angle=PI, stroke_width=6, color=INK)
    shackle.next_to(body, UP, buff=0)
    legs = VGroup(Line(shackle.get_start(), shackle.get_start() + DOWN * 0.05, stroke_width=6, color=INK),
                  Line(shackle.get_end(), shackle.get_end() + DOWN * 0.05, stroke_width=6, color=INK))
    top = VGroup(shackle, legs)
    group = VGroup(body, keyhole, top)
    group.shackle = top
    return group


def server_rack():
    frame = RoundedRectangle(width=1.5, height=2.6, corner_radius=0.08, stroke_color=GRAY, stroke_width=3,
                             fill_color=PANEL, fill_opacity=1)
    slots = VGroup()
    for i in range(4):
        y = 0.95 - i * 0.62
        slot = Rectangle(width=1.2, height=0.42, stroke_color=FAINT, stroke_width=2).shift(UP * y)
        led = Dot(radius=0.04, color=TEAL).move_to(slot.get_right() + LEFT * 0.14)
        slots.add(VGroup(slot, led))
    return VGroup(frame, slots)


def person():
    head = Circle(radius=0.18, color=SOFT, stroke_width=3)
    shoulders = Arc(radius=0.34, start_angle=0, angle=PI, color=SOFT, stroke_width=3)
    shoulders.next_to(head, DOWN, buff=0.06)
    return VGroup(head, shoulders)


class S01(NarratedScene):
    def construct(self):
        belt = [None] * 5
        counter = [0]

        def step(spawn=None, rack_point=None):
            """Advance the conveyor one slot; returns animations and the card leaving into the rack."""
            anims = []
            leaving = belt[4]
            if leaving is not None:
                anims.append(leaving.animate.move_to(rack_point).scale(0.4).set_opacity(0))
            for i in range(3, -1, -1):
                belt[i + 1] = belt[i]
                if belt[i + 1] is not None:
                    anims.append(belt[i + 1].animate.move_to([XS[i + 1], BELT_Y, 0]))
            belt[0] = None
            if spawn is not None:
                spawn.scale(0.3).move_to(SPAWN).set_opacity(0)
                self.add(spawn)
                anims.append(spawn.animate.scale(1 / 0.3).move_to([XS[0], BELT_Y, 0]).set_opacity(1))
                belt[0] = spawn
                counter[0] += 1
            return anims, leaving

        with self.beat("s01b01") as b:
            heading = Heading("Code that guards the lock")
            tag = Tag("future_scenario")
            source = Source(self.paper["short"])
            ai = Circle(radius=0.75, stroke_color=AMBER, stroke_width=4, fill_color=AMBER, fill_opacity=0.85)
            ai.move_to([-5.0, BELT_Y, 0])
            ai_label = T("AI-written code", size=30, color=AMBER).next_to(ai, DOWN, buff=0.35)
            conveyor = Line([-4.25, BELT_Y - 0.48, 0], [4.0, BELT_Y - 0.48, 0], stroke_width=4, color=MUTED)
            rollers = VGroup(*[Circle(radius=0.07, color=FAINT, stroke_width=2).move_to([x, BELT_Y - 0.6, 0])
                               for x in np.arange(-4.0, 4.0, 0.75)])
            rack = server_rack().move_to([RACK_X, -0.3, 0])
            lock = padlock().move_to(rack.get_center())
            rack_label = T("Sensitive systems", size=30).next_to(rack, DOWN, buff=0.35)
            watcher = person().move_to([XS[2], 1.55, 0])
            self.add(heading, tag, source)
            self.play(FadeIn(ai), FadeIn(ai_label), Create(conveyor), FadeIn(rollers), run_time=1.2)
            self.play(FadeIn(rack), FadeIn(lock), FadeIn(rack_label), FadeIn(watcher), run_time=1.0)
            used = 2.2
            rack_point = rack.get_center()
            for k in range(8):
                anims, leaving = step(code_card(), rack_point)
                self.play(*anims, run_time=0.75)
                if leaving is not None:
                    self.remove(leaving)
                used += 0.75
                card = belt[2]
                if card is not None and k in (4, 7):
                    sight = DashedLine(watcher[0].get_bottom() + DOWN * 0.05, card.get_top() + UP * 0.05,
                                       color=SOFT, stroke_width=2, dash_length=0.08)
                    self.play(Create(sight), card.animate.scale(1.15), run_time=0.6)
                    self.play(FadeOut(sight), card.animate.scale(1 / 1.15), run_time=0.25)
                    used += 0.85
            self.wait(max(0, b.duration - used - 0.7))
            self.play(FadeOut(watcher), run_time=0.6)

        with self.beat("s01b02") as b:
            self.remove(tag)
            tag = Tag("threat_model")
            self.add(tag)
            weights_label = T("Model weights", size=30, color=INK).next_to(rack, UP, buff=0.3)
            self.play(lock.animate.scale(1.8), FadeIn(weights_label), run_time=1.4)
            red_card = code_card(red=True)
            anims, leaving = step(red_card, rack_point)
            self.play(*anims, run_time=0.8)
            self.remove(leaving)
            anims, leaving = step(None, rack_point)
            self.play(*anims, run_time=0.8)
            self.remove(leaving)
            hidden = T("Hidden error", size=30, color=ROSE).next_to(red_card, UP, buff=0.45)
            self.play(FadeIn(hidden), Indicate(red_card.bug, color=ROSE, scale_factor=1.3), run_time=1.2)
            to_bug = Arrow(ai.get_right() + UP * 0.25, red_card.bug.get_left() + LEFT * 0.02, buff=0.05,
                           color=ROSE, stroke_width=3, max_tip_length_to_length_ratio=0.12)
            self.play(GrowArrow(to_bug), run_time=1.2)
            to_lock = CurvedArrow(hidden.get_right() + RIGHT * 0.1, lock.get_left() + LEFT * 0.08 + UP * 0.1,
                                  angle=-PI / 4, color=ROSE, stroke_width=3)
            self.play(Create(to_lock), run_time=1.6)
            shackle = lock.shackle
            for _ in range(2):
                self.play(shackle.animate.shift(UP * 0.22), run_time=0.25)
                self.play(shackle.animate.shift(DOWN * 0.22), run_time=0.2)
            self.play(shackle.animate.shift(UP * 0.22), run_time=0.25)
            used = 1.4 + 1.6 + 1.2 + 1.2 + 1.6 + 0.9 + 0.25
            self.wait(max(0, b.duration - used - 1.0))
            self.play(FadeOut(weights_label), FadeOut(hidden), FadeOut(to_bug), FadeOut(to_lock),
                      shackle.animate.shift(DOWN * 0.22), run_time=0.5)
            self.play(lock.animate.scale(1 / 1.8), run_time=0.5)

        with self.beat("s01b03") as b:
            post_l = Line([GATE_X - 0.48, BELT_Y - 0.48, 0], [GATE_X - 0.48, BELT_Y + 0.65, 0], stroke_width=6, color=TEAL)
            post_r = Line([GATE_X + 0.48, BELT_Y - 0.48, 0], [GATE_X + 0.48, BELT_Y + 0.65, 0], stroke_width=6, color=TEAL)
            bar = Line(post_l.get_end(), post_r.get_end(), stroke_width=6, color=TEAL)
            badge = Circle(radius=0.28, stroke_color=TEAL, stroke_width=3, fill_color=PANEL, fill_opacity=1)
            badge.next_to(bar, UP, buff=0.12)
            tick = VMobject(stroke_color=MUTED, stroke_width=5).set_points_as_corners(
                [LEFT * 0.13 + UP * 0.0, LEFT * 0.03 + DOWN * 0.1, RIGHT * 0.14 + UP * 0.12]).move_to(badge)
            gate = VGroup(post_l, post_r, bar, badge, tick)
            self.play(Create(VGroup(post_l, post_r, bar)), FadeIn(badge), FadeIn(tick), run_time=1.0)
            for _ in range(3):
                anims, leaving = step(None, rack_point)
                self.play(*anims, run_time=0.65)
                if leaving is not None:
                    self.remove(leaving)
            self.play(red_card.animate.move_to([GATE_X, BELT_Y, 0]), run_time=0.6)
            belt[4] = None
            tests = T("Tests pass", size=30, color=TEAL).next_to(badge, LEFT, buff=0.3)
            self.play(badge.animate.set_fill(TEAL, opacity=0.9), tick.animate.set_stroke(BG),
                      FadeIn(tests), run_time=0.8)
            self.play(red_card.animate.move_to(rack_point).scale(0.4).set_opacity(0), run_time=0.7)
            self.remove(red_card)
            ring = DashedVMobject(Circle(radius=0.93, color=ROSE, stroke_width=5), num_dashes=24).move_to(ai)
            self.play(Create(ring), run_time=1.3)
            used = 1.0 + 1.95 + 0.6 + 0.8 + 0.7 + 1.3
            self.wait(max(0, b.duration - used - 1.0))
            leftovers = [c for c in belt if c is not None]
            self.play(FadeOut(VGroup(gate, tests, rack, lock, rack_label, ai_label, rollers, *leftovers)),
                      run_time=0.9)

        with self.beat("s01b04") as b:
            self.remove(tag)
            tag = Tag("method")
            self.add(tag)
            board = RoundedRectangle(width=12.4, height=5.0, corner_radius=0.18, stroke_color=FAINT,
                                     stroke_width=2, fill_color=PANEL, fill_opacity=0.6).move_to([0, -0.45, 0])
            self.play(ReplacementTransform(conveyor, board), run_time=1.4)
            red_banner = RoundedRectangle(width=3.0, height=3.4, corner_radius=0.14, stroke_color=ROSE,
                                          stroke_width=3, fill_color=ROSE, fill_opacity=0.12).move_to([-4.4, 0.25, 0])
            blue_banner = RoundedRectangle(width=3.0, height=3.4, corner_radius=0.14, stroke_color=BLUE,
                                           stroke_width=3, fill_color=BLUE, fill_opacity=0.12).move_to([4.4, 0.25, 0])
            red_title = T("Red team", size=32, color=ROSE, weight=MEDIUM).move_to(red_banner.get_top() + DOWN * 0.42)
            blue_title = T("Blue team", size=32, color=BLUE, weight=MEDIUM).move_to(blue_banner.get_top() + DOWN * 0.42)
            self.play(FadeIn(red_banner), FadeIn(red_title), run_time=1.0)
            self.play(VGroup(ai, ring).animate.move_to(red_banner.get_center() + DOWN * 0.35), run_time=1.4)
            self.play(FadeIn(blue_banner), FadeIn(blue_title), run_time=1.0)
            trusted = Circle(radius=0.45, stroke_color=TEAL, stroke_width=4, fill_color=TEAL, fill_opacity=0.85)
            trusted.move_to(blue_banner.get_center() + LEFT * 0.6 + DOWN * 0.35)
            audit = Square(side_length=0.8, stroke_color=PALE_GOLD, stroke_width=3, fill_color=PALE_GOLD,
                           fill_opacity=0.85).move_to(blue_banner.get_center() + RIGHT * 0.65 + DOWN * 0.35)
            self.play(FadeIn(trusted, scale=0.6), FadeIn(audit, scale=0.6), run_time=1.0)
            stream = VGroup(*[code_card(scale=0.62) for _ in range(6)])
            for card in stream:
                card.move_to([-5.6, -2.35, 0])
            self.play(LaggedStart(*[Succession(FadeIn(card, run_time=0.4),
                                               card.animate(run_time=2.6).move_to([5.3, -2.35, 0]),
                                               FadeOut(card, run_time=0.4))
                                    for card in stream], lag_ratio=0.25), run_time=5.2)
            self.remove(stream)
            used = 1.4 + 1.0 + 1.4 + 1.0 + 1.0 + 5.2
            self.wait(max(0, b.duration - used))

        with self.beat("s01b05") as b:
            origin = np.array([-1.9, -1.45, 0])
            y_axis = Arrow(origin, origin + UP * 2.7, buff=0, color=SOFT, stroke_width=3,
                           max_tip_length_to_length_ratio=0.08)
            x_axis = Arrow(origin, origin + RIGHT * 3.9, buff=0, color=SOFT, stroke_width=3,
                           max_tip_length_to_length_ratio=0.06)
            safety = T("Safety", size=30).next_to(y_axis.get_end(), UP, buff=0.15)
            usefulness = T("Usefulness (scaled)", size=30).next_to(x_axis, DOWN, buff=0.3)
            question = T("?", size=56, color=AMBER, weight=SEMIBOLD).move_to(origin + RIGHT * 3.3 + UP * 2.2)
            corner = DashedVMobject(RoundedRectangle(width=1.1, height=1.1, corner_radius=0.12, color=AMBER,
                                                     stroke_width=2), num_dashes=20).move_to(question)
            self.play(GrowArrow(y_axis), FadeIn(safety), run_time=1.4)
            self.play(GrowArrow(x_axis), FadeIn(usefulness), run_time=1.4)
            self.play(FadeIn(question, scale=0.6), Create(corner), run_time=1.0)
            self.play(Indicate(question, color=AMBER, scale_factor=1.25), run_time=1.2)
