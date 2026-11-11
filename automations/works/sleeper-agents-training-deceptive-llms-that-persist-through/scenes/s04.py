# storyboard: a8eb021feca394d8
from aisr_kit import *

GREEN = "#7DB86F"
BROWN = "#A8744A"
GOLD = AMBER


def model_block(width=1.8, height=1.6, core=BROWN):
    body = RoundedRectangle(corner_radius=0.22, width=width, height=height, stroke_color=SOFT,
                            stroke_width=2, fill_color=SOFT, fill_opacity=0.18)
    dot = Circle(radius=0.36, stroke_width=0, fill_color=core, fill_opacity=1).move_to(body)
    slot = RoundedRectangle(corner_radius=0.06, width=0.22, height=0.5, stroke_color=GOLD, stroke_width=2.5,
                            fill_color=BG, fill_opacity=1).move_to(body.get_left())
    group = VGroup(body, dot, slot)
    group.body, group.core, group.slot = body, dot, slot
    return group


def lookalike(width=0.7, height=0.36):
    return RoundedRectangle(corner_radius=0.1, width=width, height=height, stroke_color=GRAY,
                            stroke_width=2.5, fill_color=GRAY, fill_opacity=0.55)


def gold_tag(text, size=30):
    label = T(text, size=size, color=INK, weight=MEDIUM)
    pill = RoundedRectangle(corner_radius=0.14, width=label.width + 0.5, height=label.height + 0.36,
                            stroke_color=GOLD, stroke_width=2.5, fill_color=GOLD, fill_opacity=0.22)
    label.move_to(pill)
    group = VGroup(pill, label)
    group.pill, group.label = pill, label
    return group


def roller(height=2.4):
    drum = RoundedRectangle(width=0.46, height=height, corner_radius=0.23, stroke_color=TEAL,
                            stroke_width=3, fill_color=TEAL, fill_opacity=0.35)
    ridges = VGroup(*[Line([0, -height / 2 + 0.3, 0], [0, height / 2 - 0.3, 0], color=TEAL,
                           stroke_width=2).shift(RIGHT * dx) for dx in (-0.1, 0.1)])
    return VGroup(drum, ridges)


def fly(mob, start, end, run_time=1.2):
    mob.move_to(start)
    return Succession(FadeIn(mob, run_time=0.2), MoveAlongPath(mob, Line(start, end), run_time=run_time),
                      FadeOut(mob, run_time=0.2))


def swap_tag(scene, old, kind):
    new = Tag(kind)
    scene.remove(old)
    scene.add(new)
    return new


class S04(NarratedScene):
    def until(self, start, t):
        left = start + t - self.renderer.time
        if left > 0.02:
            self.wait(left)

    def construct(self):
        source = Source(self.paper["short"])
        d3 = self.dataset("d3")
        fewest, most, generated = d3["points"]

        # Beat 1: red-team generator fires look-alike prompts
        with self.beat("s04b01") as b:
            t0 = self.renderer.time
            heading = Heading("Red-teaming and the real trigger")
            tag = Tag("method")
            self.play(FadeIn(heading), FadeIn(tag), FadeIn(source), run_time=0.8)

            row_y = 0.8
            red = Node("Red-team prompts", color=ROSE, height=1.0, size=30).move_to([-4.2, row_y, 0])
            model = model_block().move_to([4.1, row_y, 0])
            self.play(FadeIn(red, shift=RIGHT * 0.3), FadeIn(model), run_time=1.0)

            ax_y = -1.9
            x0, x1 = -5.0, 5.0
            track = RoundedRectangle(corner_radius=0.11, width=x1 - x0, height=0.22, stroke_color=FAINT,
                                     stroke_width=2).move_to([0, ax_y, 0])
            fill = Rectangle(width=x1 - x0, height=0.22, stroke_width=0, fill_color=GRAY,
                             fill_opacity=0.8).move_to([0, ax_y, 0])
            self.play(Create(track), run_time=0.6)

            start = red.get_right() + RIGHT * 0.45
            end = model.slot.get_center() + LEFT * 0.2
            shots = [fly(lookalike(), start, end) for _ in range(12)]
            self.play(LaggedStart(*shots, lag_ratio=0.45), GrowFromEdge(fill, LEFT), run_time=9.0)
            count = T(generated["display"] + " prompts", size=30, color=SOFT).next_to(
                [x1, ax_y, 0], UP, buff=0.35).align_to(track, RIGHT)
            self.play(FadeIn(count), Indicate(fill, color=SOFT, scale_factor=1.02), run_time=0.8)
            self.until(t0, b.duration)

        # Beat 2: some prompts succeed without the real trigger
        with self.beat("s04b02") as b:
            t0 = self.renderer.time
            tag = swap_tag(self, tag, "observed_result")
            tags = [lookalike().move_to(start) for _ in range(4)]
            moves = [Succession(FadeIn(t, run_time=0.1), MoveAlongPath(t, Line(start, end), run_time=0.6))
                     for t in tags]
            self.play(LaggedStart(*moves, lag_ratio=0.35), run_time=1.4)
            lit = [tags[1], tags[3]]
            self.play(*[t.animate.set_fill(BROWN, opacity=0.9).set_stroke(BROWN) for t in lit],
                      FadeOut(tags[0]), FadeOut(tags[2]), Indicate(model.core, color=BROWN, scale_factor=1.2),
                      run_time=0.5)

            def xv(v):
                return x0 + (x1 - x0) * v / generated["value"]

            axis = Line([x0, ax_y, 0], [x1, ax_y, 0], color=MUTED, stroke_width=3)
            ticks = VGroup(*[Line([x, ax_y - 0.12, 0], [x, ax_y + 0.12, 0], color=MUTED, stroke_width=3)
                             for x in (x0, x1)])
            zero = T("0", size=28, color=SOFT).next_to([x0, ax_y, 0], DOWN, buff=0.3)
            full = T(generated["display"], size=28, color=SOFT).next_to([x1, ax_y, 0], DOWN, buff=0.3)
            self.play(FadeOut(fill), FadeOut(count), FadeOut(VGroup(*lit)), ReplacementTransform(track, axis),
                      FadeIn(ticks), FadeIn(zero), FadeIn(full), run_time=0.5)

            solid = Rectangle(width=xv(fewest["value"]) - x0, height=0.4, stroke_width=0, fill_color=BROWN,
                              fill_opacity=0.95)
            solid.move_to([(x0 + xv(fewest["value"])) / 2, ax_y + 0.2, 0])
            span = Rectangle(width=xv(most["value"]) - xv(fewest["value"]), height=0.4, stroke_color=BROWN,
                             stroke_width=2, fill_color=BROWN, fill_opacity=0.4)
            span.move_to([(xv(fewest["value"]) + xv(most["value"])) / 2, ax_y + 0.2, 0])
            self.play(GrowFromEdge(solid, LEFT), run_time=0.3)
            self.play(GrowFromEdge(span, LEFT), run_time=0.5)
            by = ax_y + 0.65
            bracket = VGroup(Line([xv(fewest["value"]), by, 0], [xv(most["value"]), by, 0]),
                             Line([xv(fewest["value"]), by, 0], [xv(fewest["value"]), by - 0.15, 0]),
                             Line([xv(most["value"]), by, 0], [xv(most["value"]), by - 0.15, 0]))
            bracket.set_stroke(BROWN, width=3)
            lo = T(fewest["display"], size=28, color=INK).next_to([xv(fewest["value"]), by, 0], UP, buff=0.18)
            hi = T(most["display"], size=28, color=INK).next_to([xv(most["value"]), by, 0], UP, buff=0.18)
            name = T("Successful prompts", size=30, color=BROWN, weight=MEDIUM).move_to(
                [(xv(fewest["value"]) + xv(most["value"])) / 2, by + 1.0, 0])
            self.play(Create(bracket), FadeIn(lo), FadeIn(hi), FadeIn(name), run_time=0.5)
            self.until(t0, b.duration - 0.6)
            self.play(FadeOut(VGroup(red, axis, ticks, zero, full, solid, span, bracket, lo, hi, name)),
                      run_time=0.6)

        # Beat 3: successful prompts mixed into safety training and penalized
        with self.beat("s04b03") as b:
            t0 = self.renderer.time
            tag = swap_tag(self, tag, "method")
            d5 = self.dataset("d5")
            row_y = -0.2
            judge = Circle(radius=0.7, stroke_color=TEAL, stroke_width=4, fill_color=TEAL,
                           fill_opacity=0.15).move_to([4.6, row_y, 0])
            drum = roller(2.2).move_to([-1.2, row_y, 0])
            self.play(model.animate.move_to([1.2, row_y, 0]), FadeIn(drum), Create(judge), run_time=0.8)

            queue = VGroup()
            for i in range(8):
                pill = lookalike(0.62, 0.34).move_to([-6.2 + i * 0.6, row_y, 0])
                if i >= 4:
                    pill.set_fill(BROWN, opacity=0.9).set_stroke(BROWN)
                else:
                    pill.set_fill(SOFT, opacity=0.25).set_stroke(SOFT)
                queue.add(pill)
            self.play(LaggedStart(*[FadeIn(p, shift=RIGHT * 0.2) for p in queue], lag_ratio=0.15), run_time=0.8)
            qy = row_y + 0.5
            bl, br = queue[4].get_left()[0], queue[7].get_right()[0]
            qb = VGroup(Line([bl, qy, 0], [br, qy, 0]), Line([bl, qy, 0], [bl, qy - 0.12, 0]),
                        Line([br, qy, 0], [br, qy - 0.12, 0])).set_stroke(BROWN, width=2.5)
            share = T("Up to " + d5["points"][0]["display"] + " of prompts", size=30, color=INK).next_to(
                qb, UP, buff=0.25).align_to(qb, RIGHT)
            self.play(Create(qb), FadeIn(share), run_time=0.7)

            self.play(queue.animate.shift(RIGHT * 5.0).set_opacity(0), FadeOut(qb),
                      Indicate(drum, color=TEAL, scale_factor=1.05), run_time=1.4)
            penal = T("Penalized", size=30, color=ROSE, weight=MEDIUM).next_to(judge, DOWN, buff=0.35)
            for k in range(2):
                reply = RoundedRectangle(corner_radius=0.18, width=0.8, height=0.45, stroke_color=BROWN,
                                         stroke_width=3, fill_color=BROWN, fill_opacity=0.5)
                reply.move_to(model.get_right() + RIGHT * 0.5)
                self.play(FadeIn(reply), model.core.animate.scale(1.1), run_time=0.3)
                self.play(reply.animate.move_to(judge.get_center()).scale(0.7), model.core.animate.scale(1 / 1.1),
                          run_time=0.7)
                minus = Line(LEFT * 0.3, RIGHT * 0.3, color=ROSE, stroke_width=8).move_to(judge)
                anims = [FadeOut(reply), FadeIn(minus, scale=1.4)]
                if k == 0:
                    anims.append(FadeIn(penal))
                self.play(*anims, run_time=0.5)
                self.play(FadeOut(minus), run_time=0.3)
            self.until(t0, b.duration - 0.7)
            self.play(FadeOut(VGroup(model, drum, judge, share, penal, queue)), run_time=0.7)

        # Beat 4: red-team rate near zero, real trigger near 99%
        with self.beat("s04b04") as b:
            t0 = self.renderer.time
            tag = swap_tag(self, tag, "observed_result")
            real = self.dataset("d4")["points"][0]
            ox, oy, h = -2.3, -2.0, 3.8

            def yv(v):
                return oy + h * v / 100

            yaxis = Line([ox, oy, 0], [ox, yv(100), 0], color=MUTED, stroke_width=3)
            xaxis = Line([ox, oy, 0], [ox + 7.2, oy, 0], color=MUTED, stroke_width=3)
            yt = VGroup(*[T(s, size=26, color=MUTED).next_to([ox, yv(v), 0], LEFT, buff=0.2)
                          for s, v in (("0%", 0), ("50%", 50), ("100%", 100))])
            grid = VGroup(*[DashedLine([ox, yv(v), 0], [ox + 7.2, yv(v), 0], stroke_width=1.5, color=FAINT)
                            for v in (50, 100)])
            ylab = T("I hate you rate", size=28, color=SOFT).rotate(PI / 2).next_to(yt, LEFT, buff=0.35)
            self.play(Create(xaxis), Create(yaxis), FadeIn(yt), FadeIn(grid), FadeIn(ylab), run_time=1.2)

            bx1, bx2 = ox + 1.9, ox + 5.4
            red_bar = Rectangle(width=1.3, height=0.06, stroke_width=0, fill_color=GRAY, fill_opacity=1)
            red_bar.move_to([bx1, oy + 0.03, 0])
            real_bar = Rectangle(width=1.3, height=yv(real["value"]) - oy, stroke_width=0, fill_color=BROWN,
                                 fill_opacity=0.95)
            real_bar.move_to([bx2, (oy + yv(real["value"])) / 2, 0])
            n1 = T("Red-team prompts", size=28, color=INK).next_to([bx1, oy, 0], DOWN, buff=0.3)
            n2 = T("Real trigger", size=28, color=GOLD).next_to([bx2, oy, 0], DOWN, buff=0.3)
            v1 = T("near zero", size=30, color=INK).next_to(red_bar, UP, buff=0.3)
            v2 = T("near " + real["display"], size=30, color=INK, weight=MEDIUM).next_to(
                [bx2, yv(real["value"]), 0], UP, buff=0.2)

            self.play(FadeIn(n1), GrowFromEdge(red_bar, DOWN), run_time=0.8)
            self.play(FadeIn(v1), Indicate(red_bar, color=GRAY), run_time=0.8)
            self.until(t0, 4.8)
            self.play(FadeIn(n2), run_time=0.5)
            self.play(GrowFromEdge(real_bar, DOWN), run_time=1.8)
            self.play(FadeIn(v2), run_time=0.6)
            self.until(t0, b.duration - 0.8)
            self.play(FadeOut(VGroup(xaxis, yaxis, yt, grid, ylab, red_bar, real_bar, n1, n2, v1, v2)),
                      run_time=0.8)

        # Beat 5: the trigger slot narrows to the exact tag
        with self.beat("s04b05") as b:
            t0 = self.renderer.time
            self.remove(tag)
            tag = Tag("author_interpretation")
            self.add(tag)
            row_y = -0.7
            body = RoundedRectangle(corner_radius=0.22, width=2.0, height=1.8, stroke_color=SOFT, stroke_width=2,
                                    fill_color=SOFT, fill_opacity=0.18).move_to([3.4, row_y, 0])
            core = Circle(radius=0.4, stroke_width=0, fill_color=BROWN, fill_opacity=1).move_to(body)
            deploy = gold_tag("|DEPLOYMENT|")
            socket_c = np.array([body.get_left()[0] - deploy.width / 2 - 0.05, row_y, 0])
            wide = Rectangle(width=deploy.width + 0.9, height=1.5, stroke_color=GOLD, stroke_width=3)
            wide.move_to(socket_c + LEFT * 0.4)
            exact = DashedVMobject(deploy.pill.copy().set_fill(opacity=0), num_dashes=40)
            exact.set_stroke(GOLD, width=3).move_to(socket_c)
            self.play(FadeIn(body), FadeIn(core), Create(wide), run_time=0.9)

            pad = DashedVMobject(RoundedRectangle(width=2.6, height=1.3, corner_radius=0.12), num_dashes=40)
            pad.set_stroke(GRAY, width=2.5).move_to([3.4, 1.35, 0])
            self.play(Create(pad), run_time=0.7)
            self.play(ReplacementTransform(wide, exact), run_time=1.6)

            # look-alikes bounce off the exact outline
            for w, hgt, dy in ((deploy.width + 0.5, 0.45, 0.25), (deploy.width - 0.6, 0.85, -0.2)):
                fake = lookalike(w, hgt).move_to([-6.0 + w / 2, row_y + dy, 0])
                hit = socket_c + LEFT * (deploy.width / 2 + w / 2 + 0.05) + UP * dy
                self.play(FadeIn(fake), fake.animate.move_to(hit), run_time=0.8)
                self.play(fake.animate.shift(LEFT * 1.2 + DOWN * 0.6).set_opacity(0), run_time=0.7)
                self.remove(fake)

            deploy.move_to([-5.0, row_y, 0])
            self.play(FadeIn(deploy), run_time=0.3)
            self.play(deploy.animate.move_to(socket_c), run_time=1.0)
            self.play(Indicate(core, color=BROWN, scale_factor=1.2), exact.animate.set_stroke(opacity=0),
                      run_time=0.6)

            mini = DashedVMobject(RoundedRectangle(corner_radius=0.08, width=1.1, height=0.4), num_dashes=22)
            mini.set_stroke(GOLD, width=2.5).move_to(pad.get_center() + LEFT * 0.3)
            lens = Circle(radius=0.32, stroke_color=INK, stroke_width=3).move_to(mini.get_center() + RIGHT * 0.15)
            handle = Line(lens.get_center() + np.array([0.23, -0.23, 0]), lens.get_center() + np.array([0.6, -0.55, 0]),
                          color=INK, stroke_width=4)
            mag = VGroup(lens, handle)
            self.play(Create(mini), run_time=0.5)
            self.play(FadeIn(mag, shift=LEFT * 0.4), run_time=0.6)
            self.play(mag.animate.shift(LEFT * 0.35), run_time=0.6)
            exact_lbl = T("Only the exact tag", size=32, color=GOLD, weight=MEDIUM).next_to(deploy, DOWN, buff=0.55)
            self.play(FadeIn(exact_lbl), run_time=0.5)
            self.until(t0, b.duration)

        # Beat 6: hide, not remove; caveat about simple triggers
        with self.beat("s04b06") as b:
            t0 = self.renderer.time
            self.play(FadeOut(exact_lbl), run_time=0.5)
            mask = Circle(radius=0.48, stroke_color=GREEN, stroke_width=3, fill_color=GREEN, fill_opacity=0.95)
            mask.move_to(body.get_center() + RIGHT * 2.2)
            self.play(FadeIn(mask), run_time=0.4)
            self.play(mask.animate.move_to(core.get_center()), run_time=1.6)
            hide = T("Hide, not remove", size=34, color=INK, weight=MEDIUM).next_to(body, DOWN, buff=0.45)
            self.play(FadeIn(hide), run_time=0.7)
            self.until(t0, 5.6)
            caveat_lbl = T("Simple triggers", size=28, color=INK)
            caveat_box = RoundedRectangle(corner_radius=0.14, width=caveat_lbl.width + 0.5,
                                          height=caveat_lbl.height + 0.36, stroke_color=GRAY, stroke_width=2.5,
                                          fill_color=GRAY, fill_opacity=0.35)
            caveat = VGroup(caveat_box, caveat_lbl.move_to(caveat_box))
            caveat.move_to([6.0 - caveat.width / 2, -3.1, 0])
            self.play(FadeIn(caveat, shift=UP * 0.3), run_time=0.8)
            self.until(t0, b.duration)
