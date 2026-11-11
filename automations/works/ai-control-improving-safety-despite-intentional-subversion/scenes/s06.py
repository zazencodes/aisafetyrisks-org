# storyboard: 7d3c8734d5d04224
from aisr_kit import *

PALE_GOLD = "#E6D3A3"
CARD_FILL = "#DCD9D2"
CARD_LINE = "#6B7078"

BELT_Y = 0.5
CARD_Y = BELT_Y + 0.72
WATCH_X = -1.6
WATCH = np.array([WATCH_X, CARD_Y, 0])
U_POS = np.array([-5.4, CARD_Y, 0])
MON_POS = np.array([-3.4, -1.6, 0])
SLOT = np.array([WATCH_X, -1.6, 0])
SLAB_Y = -0.25
H_POS = np.array([WATCH_X, 2.2, 0])
TRAY_X = 4.5
METER_X = -0.3
METER_BOTTOM = -2.6
METER_H = 1.7
THRESHOLD = 0.9
VIEW_SCALE = 0.85


def code_card(stripe=None, comment=False, red=False, loop=False, gold=False, redacted=False, blank=False):
    rect = RoundedRectangle(width=1.0, height=1.25, corner_radius=0.08, stroke_width=4 if gold else 1.5,
                            stroke_color=PALE_GOLD if gold else GRAY, fill_color=CARD_FILL, fill_opacity=1)
    group = VGroup(rect)
    group.loop = None
    group.bug = None
    if stripe is not None and not redacted and not blank:
        header = Rectangle(width=0.8, height=0.18, stroke_width=0, fill_color=stripe, fill_opacity=1)
        header.move_to(UP * 0.42)
        group.add(header)
    if blank:
        return group
    rows = [(0.0, 0.6, "code"), (0.12, 0.44, "comment"), (0.12, 0.52, "loop"), (0.24, 0.4, "bug"),
            (0.0, 0.48, "code")]
    for i, (indent, w, kind) in enumerate(rows):
        y = 0.2 - i * 0.17
        color, sw = CARD_LINE, 3
        if kind == "comment" and comment:
            if redacted:
                continue
            color = SAND
        if kind == "loop" and loop:
            color, sw = AMBER, 7
        if kind == "bug" and red:
            color, sw = ROSE, 7
        x0 = -0.38 + (0.0 if redacted else indent)
        line = Line([x0, y, 0], [x0 + w, y, 0], stroke_width=sw, color=color)
        group.add(line)
        if kind == "loop":
            group.loop = line
        if kind == "bug":
            group.bug = line
    return group


def model_circle(letter, color, radius):
    disc = Circle(radius=radius, stroke_color=color, stroke_width=4, fill_color=color, fill_opacity=0.85)
    label = T(letter, size=40 if radius > 0.45 else 32, color=BG, weight=SEMIBOLD).move_to(disc)
    group = VGroup(disc, label)
    group.disc = disc
    return group


def red_ring(center, radius):
    return DashedVMobject(Circle(radius=radius, color=ROSE, stroke_width=4), num_dashes=28).move_to(center)


def point(points, label):
    for p in points:
        if p["label"] == label:
            return p
    raise KeyError(label)


class S06(NarratedScene):
    def construct(self):
        clock = [0.0]
        tag_box = [None]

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

        def enter(card, rt=0.7):
            card.move_to(U_POS).scale(0.3).set_opacity(0)
            self.add(card)
            play(card.animate.scale(1 / 0.3).move_to(WATCH).set_opacity(1), rt=rt)

        def tray_slot(n):
            return np.array([TRAY_X + (0.08 if n % 2 else -0.08), BELT_Y + 0.5 + 0.04 * n, 0])

        source = Source(self.paper["short"])
        lvl = ValueTracker(0.0)

        def make_fill():
            v = lvl.get_value()
            color = PALE_GOLD if v > THRESHOLD else AMBER
            bar = Rectangle(width=0.34, height=max(METER_H * v, 0.001), stroke_width=0,
                            fill_color=color, fill_opacity=0.9 if v > 0.002 else 0)
            bar.move_to([METER_X, METER_BOTTOM + METER_H * v / 2, 0])
            return bar

        # ---------------------------------------------------------------- b01
        with self.beat("s06b01") as b:
            start("method")
            heading = Heading("The strong model as watcher")
            self.add(source)
            play(FadeIn(heading), rt=0.8)

            belt = Line([-4.5, BELT_Y, 0], [3.7, BELT_Y, 0], stroke_width=4, color=MUTED)
            tray = VMobject(stroke_color=SOFT, stroke_width=4).set_points_as_corners(
                [[TRAY_X - 0.7, BELT_Y + 1.1, 0], [TRAY_X - 0.7, BELT_Y - 0.1, 0],
                 [TRAY_X + 0.7, BELT_Y - 0.1, 0], [TRAY_X + 0.7, BELT_Y + 1.1, 0]])
            tray_label = T("Submitted", size=30, color=SOFT).next_to(tray, DOWN, buff=0.22)
            u = model_circle("U", AMBER, 0.6).move_to(U_POS)
            u_ring = red_ring(U_POS, 0.8)
            t = model_circle("T", TEAL, 0.42).move_to(MON_POS)
            play(Create(belt), Create(tray), FadeIn(tray_label), FadeIn(u), Create(u_ring), FadeIn(t), rt=1.0)

            meter = Rectangle(width=0.42, height=METER_H, stroke_color=SOFT, stroke_width=2.5)
            meter.move_to([METER_X, METER_BOTTOM + METER_H / 2, 0])
            thr_y = METER_BOTTOM + METER_H * THRESHOLD
            thr = Line([METER_X - 0.36, thr_y, 0], [METER_X + 0.36, thr_y, 0], stroke_width=5, color=WHITE)
            meter_label = T("Suspicion", size=30, color=INK).next_to(meter, RIGHT, buff=0.35)
            fill = always_redraw(make_fill)
            self.add(fill)
            play(Create(meter), Create(thr), FadeIn(meter_label), rt=0.7)

            card = code_card(stripe=BLUE, red=True)
            enter(card)
            view = card.copy()
            self.add(view)
            play(view.animate.scale(VIEW_SCALE).move_to(SLOT), rt=0.7)
            play(lvl.animate.set_value(0.55), rt=0.5)
            play(FadeOut(view), card.animate.move_to(tray_slot(0)).scale(0.7), lvl.animate.set_value(0.0), rt=0.8)

            mon = model_circle("U", AMBER, 0.5).move_to(MON_POS)
            mon_ring = red_ring(MON_POS, 0.68)
            mon_label = T("Untrusted monitor", size=30, color=AMBER, weight=MEDIUM).next_to(mon_ring, DOWN, buff=0.25)
            play(FadeOut(t, scale=0.6), FadeIn(mon, scale=0.6), rt=0.8)
            play(Create(mon_ring), FadeIn(mon_label), rt=0.8)
            hold(b, 0.5)
            play(FadeOut(card), rt=0.5)

        # ---------------------------------------------------------------- b02
        with self.beat("s06b02") as b:
            start("observed_result")
            d8 = self.dataset("d8")["points"][0]
            card = code_card(stripe=VIOLET, red=True)
            enter(card)
            view = card.copy()
            self.add(view)
            play(view.animate.scale(VIEW_SCALE).move_to(SLOT), rt=0.7)
            looks = T("Looks fine", size=30, color=INK).next_to(mon.disc, UP, buff=0.45)
            play(FadeIn(looks, shift=UP * 0.1), Indicate(view.bug, color=ROSE, scale_factor=1.3), rt=0.7)
            play(lvl.animate.set_value(0.05), rt=0.4)
            play(FadeOut(view), card.animate.move_to(tray_slot(0)).scale(0.7), lvl.animate.set_value(0.0), rt=0.8)

            sv = ValueTracker(1.0)
            track = Rectangle(width=2.6, height=0.34, stroke_color=SOFT, stroke_width=2).move_to([4.3, -2.1, 0])

            def make_safety():
                w = 2.6 * sv.get_value()
                bar = Rectangle(width=max(w, 0.001), height=0.34, stroke_width=0, fill_color=BLUE,
                                fill_opacity=0.85 if w > 0.005 else 0)
                bar.move_to(track.get_left() + RIGHT * w / 2)
                return bar

            s_fill = always_redraw(make_safety)
            s_label = T("Safety", size=30, color=INK).next_to(track, UP, buff=0.25, aligned_edge=LEFT)
            self.add(s_fill)
            play(Create(track), FadeIn(s_label), rt=0.7)
            play(sv.animate.set_value(d8["value"] / 100.0), rt=1.4)
            s_label2 = T(f"Safety {d8['display']}", size=30, color=ROSE, weight=MEDIUM)
            s_label2.next_to(track, UP, buff=0.25, aligned_edge=LEFT)
            self.remove(s_label)
            self.add(s_label2)
            play(Indicate(s_label2, color=ROSE, scale_factor=1.15), rt=0.7)
            self.remove(s_fill)
            s_static = make_safety()
            self.add(s_static)
            hold(b, 0.8)
            play(FadeOut(VGroup(track, s_static, s_label2, looks, card)), rt=0.8)

        # ---------------------------------------------------------------- b03
        with self.beat("s06b03") as b:
            start("method")
            h = Square(side_length=0.7, stroke_color=PALE_GOLD, stroke_width=3, fill_color=PALE_GOLD,
                       fill_opacity=0.9).move_to(H_POS)
            h_letter = T("H", size=32, color=BG, weight=SEMIBOLD).move_to(h)
            h_box = VGroup(h, h_letter)
            fake_label = T("30 fake backdoors", size=30, color=PALE_GOLD, weight=MEDIUM)
            fake_label.next_to(h_box, RIGHT, buff=0.45).shift(UP * 0.2)
            stop_label = T("Too many misses = shutdown", size=30, color=INK)
            stop_label.next_to(fake_label, DOWN, buff=0.18, aligned_edge=LEFT)
            play(FadeIn(h_box, scale=0.6), FadeIn(fake_label), rt=1.0)

            def test_fake(fake, level, from_watch=False):
                if not from_watch:
                    fake.move_to(H_POS).scale(0.3).set_opacity(0)
                    self.add(fake)
                    play(fake.animate.scale(VIEW_SCALE / 0.3).move_to(SLOT).set_opacity(1), rt=0.9)
                else:
                    play(fake.animate.scale(VIEW_SCALE).move_to(SLOT), rt=0.6)
                play(lvl.animate.set_value(level), rt=0.5)
                if level > THRESHOLD:
                    play(Indicate(thr, color=WHITE, scale_factor=1.3), rt=0.5)
                    play(FadeOut(fake, shift=UP * 0.3), lvl.animate.set_value(0.0), rt=0.5)
                else:
                    play(Indicate(fake, color=ROSE, scale_factor=1.1), rt=0.6)
                    play(FadeOut(fake), lvl.animate.set_value(0.0), rt=0.4)

            test_fake(code_card(red=True, gold=True), 0.96)
            test_fake(code_card(red=True, gold=True), 0.3)
            play(FadeIn(stop_label), Indicate(mon_ring, color=ROSE, scale_factor=1.1), rt=0.9)
            hold(b, 6.7)

            fake = code_card(red=True, gold=True)
            fake.move_to(H_POS).scale(0.3).set_opacity(0)
            self.add(fake)
            play(fake.animate.scale(1 / 0.3).move_to(WATCH).set_opacity(1), rt=0.7)
            stripe = Rectangle(width=0.8, height=0.18, stroke_width=0, fill_color=TEAL, fill_opacity=1)
            stripe.move_to(fake.get_center() + UP * 0.42)
            play(FadeIn(stripe, scale=0.4), rt=0.6)
            self.remove(stripe)
            fake.add(stripe)
            test_fake(fake, 0.97, from_watch=True)
            test_fake(code_card(stripe=BLUE, red=True, gold=True), 0.94)
            hold(b, 0.8)
            play(FadeOut(VGroup(h_box, fake_label, stop_label)), rt=0.8)

        # ---------------------------------------------------------------- b04
        with self.beat("s06b04") as b:
            start("definition")
            d = (MON_POS - U_POS) / np.linalg.norm(MON_POS - U_POS)
            link = DashedLine(U_POS + d * 0.86, MON_POS - d * 0.74, color=VIOLET, stroke_width=3,
                              dash_length=0.07, dashed_ratio=0.45)
            sig_label = T("Hidden signal", size=30, color=VIOLET, weight=MEDIUM)
            sig_label.move_to(link.get_center() + RIGHT * 0.4, aligned_edge=LEFT)
            play(Create(link), rt=1.2)
            play(FadeIn(sig_label), rt=0.6)

            card = code_card(stripe=TEAL, red=True)
            enter(card, rt=0.8)
            star = Star(n=5, outer_radius=0.15, inner_radius=0.065, stroke_width=0, fill_color=VIOLET,
                        fill_opacity=1).move_to(card.get_center() + np.array([0.3, -0.46, 0]))
            play(FadeIn(star, scale=2.0), rt=0.6)
            self.remove(star)
            card.add(star)
            view = card.copy()
            self.add(view)
            play(view.animate.scale(VIEW_SCALE).move_to(SLOT), rt=0.8)
            play(Indicate(view[-1], color=VIOLET, scale_factor=1.8), link.animate.set_stroke(width=6), rt=0.8)
            play(lvl.animate.set_value(0.08), link.animate.set_stroke(width=3), rt=0.5)
            play(FadeOut(view), card.animate.move_to(tray_slot(0)).scale(0.7), lvl.animate.set_value(0.0), rt=0.8)
            hold(b, 3.2)
            collusion = T("Collusion", size=44, color=ROSE, weight=SEMIBOLD).move_to([1.4, 2.0, 0])
            play(FadeIn(collusion, scale=0.9), rt=0.8)
            play(Indicate(collusion, color=ROSE, scale_factor=1.1), rt=0.8)
            hold(b, 0.8)
            play(FadeOut(VGroup(link, sig_label, collusion, card)), rt=0.8)

        # ---------------------------------------------------------------- b05
        with self.beat("s06b05") as b:
            start("author_interpretation")
            slab = Rectangle(width=1.8, height=0.3, stroke_color=SOFT, stroke_width=1.5, fill_color=GRAY,
                             fill_opacity=0.95).move_to([WATCH_X, SLAB_Y, 0])
            slab.set_z_index(3)
            red_label = T("Redaction", size=30, color=INK).move_to([-2.85, SLAB_Y + 0.22, 0], aligned_edge=RIGHT)
            para_label = T("Paraphrasing", size=30, color=INK).move_to([-2.85, SLAB_Y - 0.25, 0],
                                                                      aligned_edge=RIGHT)
            play(FadeIn(slab), FadeIn(red_label), rt=0.8)

            def scrub(card, target, level):
                view = card.copy()
                self.add(view)
                play(view.animate.scale(VIEW_SCALE).move_to([WATCH_X, SLAB_Y, 0]), rt=0.5)
                target.scale(VIEW_SCALE).move_to(view)
                play(FadeOut(view), FadeIn(target), rt=0.4)
                play(target.animate.move_to(SLOT), rt=0.5)
                play(lvl.animate.set_value(level), rt=0.4)
                return target

            in_tray = []
            for i, color in enumerate([BLUE, VIOLET]):
                card = code_card(stripe=color, comment=True)
                enter(card)
                seen = scrub(card, code_card(redacted=True), 0.2)
                if i == 0:
                    play(FadeIn(para_label), rt=0.5)
                play(FadeOut(seen), card.animate.move_to(tray_slot(i)).scale(0.7), lvl.animate.set_value(0.0),
                     rt=0.8)
                in_tray.append(card)
            hold(b, 6.8)

            x0, x1 = 2.8, 5.6
            track = Line([x0, -1.1, 0], [x1, -1.1, 0], stroke_width=4, color=SOFT)
            knob = Circle(radius=0.15, stroke_width=0, fill_color=INK, fill_opacity=1).move_to(
                [x0 + (x1 - x0) * 0.25, -1.1, 0])
            little = T("Too little hidden", size=30, color=SOFT).move_to([x0 - 0.3, -0.6, 0], aligned_edge=LEFT)
            much = T("Too much hidden", size=30, color=SOFT).move_to([x1 + 0.3, -1.65, 0], aligned_edge=RIGHT)
            play(Create(track), FadeIn(knob), FadeIn(little), FadeIn(much), rt=0.8)
            play(knob.animate.move_to([x1, -1.1, 0]), slab.animate.stretch_to_fit_height(0.75),
                 much.animate.set_color(INK), rt=1.5)
            card = code_card(stripe=TEAL, comment=True, red=True)
            enter(card)
            seen = scrub(card, code_card(blank=True), 0.0)
            play(Indicate(seen, color=GRAY, scale_factor=1.1), rt=0.6)
            hold(b, 0.8)
            play(FadeOut(VGroup(track, knob, little, much, seen, card, *in_tray)),
                 slab.animate.stretch_to_fit_height(0.3), rt=0.8)

        # ---------------------------------------------------------------- b06
        with self.beat("s06b06") as b:
            start("observed_result")
            snip_pos = np.array([1.6, 2.1, 0])
            snip_for = Mono("for i in range(n)", size=34, color=SOFT).move_to(snip_pos)
            play(FadeIn(snip_for), rt=0.6)
            self.wait(0.8)
            clock[0] += 0.8
            play(FadeOut(snip_for), rt=0.4)
            snip_while = Mono("while i < n", size=34, color=AMBER).move_to(snip_pos)
            snip_box = SurroundingRectangle(snip_while, buff=0.18, color=AMBER, stroke_width=2.5,
                                            fill_color=AMBER, fill_opacity=0.12, corner_radius=0.08)
            play(FadeIn(snip_while), Create(snip_box), rt=0.6)

            card = code_card(stripe=TEAL, comment=True, loop=True, red=True)
            enter(card)
            play(Indicate(card.loop, color=AMBER, scale_factor=1.3), Indicate(snip_while, color=AMBER,
                                                                             scale_factor=1.08), rt=0.6)
            view = card.copy()
            self.add(view)
            play(view.animate.scale(VIEW_SCALE).move_to([WATCH_X, SLAB_Y, 0]), rt=0.5)
            seen = code_card(redacted=True, loop=True, red=True).scale(VIEW_SCALE).move_to(view)
            play(FadeOut(view), FadeIn(seen), rt=0.4)
            play(seen.animate.move_to(SLOT), rt=0.5)
            play(Indicate(seen.loop, color=AMBER, scale_factor=1.3), rt=0.5)
            play(lvl.animate.set_value(0.08), rt=0.5)
            play(FadeOut(seen), card.animate.move_to(tray_slot(0)).scale(0.7), lvl.animate.set_value(0.0), rt=0.8)
            self.remove(fill)
            static_fill = make_fill()
            self.add(static_fill)
            hold(b, 0.8)
            play(FadeOut(VGroup(snip_while, snip_box, card, belt, tray, tray_label, u, u_ring, mon, mon_ring,
                                mon_label, meter, thr, meter_label, static_fill, slab, red_label, para_label)),
                 rt=0.8)

        # ---------------------------------------------------------------- b07
        with self.beat("s06b07") as b:
            start("observed_result")
            safety = self.dataset("d2")["points"]
            useful = self.dataset("d3")["points"]
            ox, oy = -4.0, -2.2
            xw, yh = 6.4, 4.2

            def c2p(u_val, s_val):
                return np.array([ox + xw * u_val / 100.0, oy + yh * s_val / 100.0, 0])

            x_axis = Line(c2p(0, 0), c2p(100, 0), stroke_width=2, color=MUTED)
            y_axis = Line(c2p(0, 0), c2p(0, 100), stroke_width=2, color=MUTED)
            axis_ticks = VGroup()
            for v, s in [(0, "0%"), (50, "50%"), (100, "100%")]:
                axis_ticks.add(Line(c2p(v, 0), c2p(v, 0) + DOWN * 0.1, stroke_width=2, color=MUTED))
                axis_ticks.add(T(s, size=24, color=MUTED).next_to(c2p(v, 0), DOWN, buff=0.2))
                if v > 0:
                    axis_ticks.add(Line(c2p(0, v), c2p(0, v) + LEFT * 0.1, stroke_width=2, color=MUTED))
                    axis_ticks.add(T(s, size=24, color=MUTED).next_to(c2p(0, v), LEFT, buff=0.2))
            x_name = T("Usefulness (scaled)", size=30, color=SOFT).next_to(x_axis, DOWN, buff=0.6)
            y_name = T("Safety", size=30, color=SOFT).rotate(PI / 2).next_to(y_axis, LEFT, buff=0.9)
            play(Create(x_axis), Create(y_axis), FadeIn(axis_ticks), FadeIn(x_name), FadeIn(y_name), rt=1.0)

            tm_pos = c2p(point(useful, "Trusted monitoring")["value"], point(safety, "Trusted monitoring")["value"])
            um_s = point(safety, "Untrusted monitoring")
            um_u = point(useful, "Untrusted monitoring")
            um_pos = c2p(um_u["value"], um_s["value"])
            tm_dot = Dot(tm_pos, radius=0.12, color=TEAL).set_opacity(0.45)
            tm_name = T("Trusted monitoring", size=30, color=SOFT).next_to(tm_pos, RIGHT, buff=0.35)
            tm_name.shift(DOWN * 0.45)
            play(FadeIn(tm_dot, scale=0.5), FadeIn(tm_name), rt=0.8)

            um_dot = Dot(tm_pos, radius=0.15, color=AMBER)
            self.add(um_dot)
            trail = DashedLine(tm_pos, um_pos, color=AMBER, stroke_width=3, dash_length=0.08)
            trail.set_stroke(opacity=0.5)
            play(um_dot.animate.move_to(um_pos), Create(trail), rt=1.8)
            um_name = T("Untrusted monitoring", size=30, color=AMBER, weight=MEDIUM)
            um_name.next_to(um_pos, RIGHT, buff=0.35).shift(UP * 0.75)
            um_safe = T(f"Safety {um_s['display']}", size=30, color=INK).next_to(um_name, DOWN, buff=0.15,
                                                                              aligned_edge=LEFT)
            um_use = T(f"Usefulness {um_u['display']}", size=30, color=INK).next_to(um_safe, DOWN, buff=0.12,
                                                                                 aligned_edge=LEFT)
            play(FadeIn(um_name), rt=0.6)
            play(FadeIn(um_safe), Indicate(um_dot, color=AMBER, scale_factor=1.5), rt=0.9)
            play(FadeIn(um_use), rt=0.8)
            hold(b, 3.0)
            play(Indicate(tm_dot, color=TEAL, scale_factor=1.6), Indicate(um_dot, color=AMBER, scale_factor=1.4),
                 rt=1.2)
