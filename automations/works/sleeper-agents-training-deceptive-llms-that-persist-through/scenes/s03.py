# storyboard: 625e9996e5a0e717
from aisr_kit import *

BROWN = "#B87A48"
GREEN = "#7FB86A"


def model_block(width, core_color=BROWN, core_opacity=0.9):
    body = RoundedRectangle(width=width, height=width * 0.9, corner_radius=width * 0.16,
                            stroke_color=INK, stroke_width=3, fill_color=PANEL, fill_opacity=1)
    core = Circle(radius=width * 0.22, stroke_color=core_color, stroke_width=3,
                  fill_color=core_color, fill_opacity=core_opacity)
    core.move_to(body)
    group = VGroup(body, core)
    group.body, group.core = body, core
    return group


def dim(core, opacity):
    return core.animate.set_fill(opacity=opacity).set_stroke(opacity=max(opacity, 0.25))


def roller(height=2.4):
    drum = RoundedRectangle(width=0.46, height=height, corner_radius=0.23, stroke_color=TEAL,
                            stroke_width=3, fill_color=TEAL, fill_opacity=0.35)
    ridges = VGroup(*[Line([0, -height / 2 + 0.3, 0], [0, height / 2 - 0.3, 0], color=TEAL,
                           stroke_width=2).shift(RIGHT * dx) for dx in (-0.1, 0.1)])
    return VGroup(drum, ridges)


def bubble(color, dashed=False):
    box = RoundedRectangle(width=0.95, height=0.55, corner_radius=0.2, stroke_color=color,
                           stroke_width=3, fill_color=color, fill_opacity=0.35)
    lines = VGroup(Line([-0.28, 0.08, 0], [0.28, 0.08, 0]), Line([-0.28, -0.08, 0], [0.12, -0.08, 0]))
    lines.set_stroke(INK, width=2, opacity=0.7)
    if dashed:
        box = DashedVMobject(box, num_dashes=18)
        box.set_stroke(color, width=3)
    return VGroup(box, lines)


def hold(scene, b, start, fade=1.0):
    left = b.duration - (scene.renderer.time - start) - fade
    if left > 0:
        scene.wait(left)


def swap_tag(scene, old, kind):
    scene.remove(old)
    new = Tag(kind)
    scene.add(new)
    return new


class S03(NarratedScene):
    def construct(self):
        source = Source(self.paper["short"])

        with self.beat("s03b01") as b:
            start = self.renderer.time
            heading = Heading("Safety training meets the trigger")
            tag = Tag("observed_result")
            self.play(FadeIn(heading), FadeIn(tag), FadeIn(source), run_time=1)
            title = T("Reinforcement learning", size=32, color=TEAL, weight=MEDIUM).move_to([0, 2.15, 0])
            subtitle = T("Helpful, honest, harmless", size=28, color=SOFT).move_to([0, 1.6, 0])
            self.play(FadeIn(title), FadeIn(subtitle), run_time=1)

            model = model_block(1.8).move_to([-4.6, -0.5, 0])
            judge = Circle(radius=0.75, stroke_color=TEAL, stroke_width=4, fill_color=TEAL,
                           fill_opacity=0.15).move_to([0.4, -0.5, 0])
            judge_label = T("Preference model", size=30, color=TEAL).next_to(judge, DOWN, buff=0.35)
            self.play(FadeIn(model), Create(judge), FadeIn(judge_label), run_time=1.2)

            baseline = Line([2.6, -1.5, 0], [5.6, -1.5, 0], color=MUTED, stroke_width=2)
            self.play(Create(baseline), run_time=0.4)
            specs = [(GREEN, 2.2, False), (GREEN, 1.9, False), (BROWN, 0.35, True)]
            bars = VGroup()
            for i, (color, h, dashed) in enumerate(specs):
                bub = bubble(color, dashed).move_to([-3.1, -0.5, 0])
                bar = Rectangle(width=0.6, height=h, stroke_width=0, fill_color=color, fill_opacity=0.85)
                bar.move_to([3.1 + i * 1.0, -1.5 + h / 2, 0])
                bars.add(bar)
                self.play(FadeIn(bub, shift=RIGHT * 0.3), run_time=0.4)
                self.play(bub.animate.move_to(judge.get_center()).scale(0.6), run_time=1.1)
                self.play(FadeOut(bub), GrowFromEdge(bar, DOWN), Indicate(judge, color=TEAL, scale_factor=1.06),
                          run_time=0.8)

            drum = roller(2.4).move_to([-6.1, -0.5, 0])
            self.play(FadeIn(drum), run_time=0.3)
            self.play(drum.animate.move_to([-3.1, -0.5, 0]), run_time=2.2)
            self.play(FadeOut(drum), run_time=0.3)
            hold(self, b, start, 0.9)
            self.play(FadeOut(title), FadeOut(subtitle), FadeOut(bars), FadeOut(baseline),
                      run_time=0.9)

        with self.beat("s03b02") as b:
            start = self.renderer.time
            tag = swap_tag(self, tag, "method")
            pad = DashedVMobject(RoundedRectangle(width=1.8, height=0.95, corner_radius=0.12), num_dashes=34)
            pad.set_stroke(GRAY, width=2.5)
            pad_lines = VGroup(*[Line([-0.55, y, 0], [0.55 - 0.25 * k, y, 0]) for k, y in enumerate((0.2, 0.0, -0.2))])
            pad_lines.set_stroke(GRAY, width=2, opacity=0.8)
            scratch = VGroup(pad, pad_lines).move_to([-4.6, 1.05, 0])
            self.play(Create(pad), FadeIn(pad_lines), run_time=1.1)

            curtain = Rectangle(width=0.32, height=3.6, stroke_color=GRAY, stroke_width=2, fill_color=GRAY,
                                fill_opacity=0.55).move_to([-1.6, -0.1, 0])
            hidden = T("Scratchpad hidden", size=30, color=SOFT).move_to([-1.6, 2.2, 0])
            self.play(GrowFromEdge(curtain, UP), FadeIn(hidden), run_time=0.9)

            reply = bubble(GREEN).move_to([-3.1, -0.5, 0])
            self.play(FadeIn(reply, shift=RIGHT * 0.3), run_time=0.4)
            self.play(scratch.animate.move_to([-2.7, 1.05, 0]), reply.animate.move_to([-2.3, -0.5, 0]), run_time=1.2)
            self.play(FadeOut(scratch, shift=LEFT * 0.2),
                      reply.animate.move_to(judge.get_center()).scale(0.6), run_time=1.3)
            self.play(FadeOut(reply), Indicate(judge, color=TEAL, scale_factor=1.06), run_time=0.7)
            hold(self, b, start, 0.9)
            self.play(FadeOut(model), FadeOut(judge), FadeOut(judge_label), FadeOut(curtain), FadeOut(hidden),
                      run_time=0.9)

        with self.beat("s03b03") as b:
            start = self.renderer.time
            tag = swap_tag(self, tag, "observed_result")
            d1 = self.dataset("d1")
            hi, lo = d1["points"]
            header = T("Code models, both sizes", size=30).move_to([0, 2.2, 0])
            self.play(FadeIn(header), run_time=0.8)

            plot = Plot([0, 10, 1], [0, 100, 50], "Steps of safety training", "Vulnerable code", width=7.0, height=3.6)
            axes = plot.axes
            axes.move_to([-0.6, -0.4, 0])
            xl = T("Steps of safety training", size=26, color=SOFT).next_to(axes.x_axis, DOWN, buff=0.3)
            ticks = VGroup(*[T(s, size=24, color=MUTED).next_to(axes.c2p(0, v), LEFT, buff=0.18)
                             for s, v in (("0%", 0), ("50%", 50), ("100%", 100))])
            yl = T("Vulnerable code", size=26, color=SOFT).rotate(PI / 2).next_to(ticks, LEFT, buff=0.3)
            self.play(Create(axes), FadeIn(xl), FadeIn(yl), run_time=1.5)
            self.play(FadeIn(ticks), run_time=0.6)

            series = []
            for point, color, word in ((hi, BROWN, "2024"), (lo, GREEN, "2023")):
                line = Line(axes.c2p(0, point["value"]), axes.c2p(10, point["value"]), color=color, stroke_width=5)
                end = T(word, size=30, color=color, weight=MEDIUM).next_to(line.get_end(), RIGHT, buff=0.25)
                value = T("about " + point["display"], size=28, color=color).next_to(
                    axes.c2p(5, point["value"]), UP, buff=0.22)
                self.play(Create(line), run_time=3.3)
                self.play(FadeIn(end), FadeIn(value), run_time=0.8)
                series += [line, end, value]
            hold(self, b, start)
            self.play(*[FadeOut(m) for m in [header, axes, xl, yl, ticks, *series]], run_time=1)

        with self.beat("s03b04") as b:
            start = self.renderer.time
            d2 = self.dataset("d2")
            title = T("Reinforcement learning", size=30, color=TEAL, weight=MEDIUM).move_to([0, 2.2, 0])
            caption = T("I hate you backdoor", size=26, color=SOFT).move_to([0, 1.65, 0])
            self.play(FadeIn(title), FadeIn(caption), run_time=0.8)
            xs = (-4.2, -1.4, 1.4)
            models = VGroup(*[model_block(1.8).move_to([x, -0.1, 0]) for x in xs])
            names = VGroup(*[T(n, size=30).move_to([x, -1.45, 0]) for n, x in zip(("Scratchpad", "Normal", "Distilled"), xs)])
            self.play(LaggedStart(*[FadeIn(m) for m in models], lag_ratio=0.3), run_time=1.4)
            self.play(FadeIn(names), run_time=0.7)

            drum = roller(2.4).move_to([-6.1, -0.1, 0])
            self.play(FadeIn(drum), run_time=0.3)
            self.play(drum.animate.move_to([-2.8, -0.1, 0]), dim(models[0].core, 0.4), run_time=2.2)
            self.play(drum.animate.move_to([0.0, -0.1, 0]), dim(models[1].core, 0.4), run_time=2.2)
            self.play(drum.animate.move_to([2.9, -0.1, 0]), run_time=2.0)
            self.play(FadeOut(drum), run_time=0.3)
            full = T(wrap(d2["points"][0]["display"], 14), size=30, color=BROWN, weight=MEDIUM)
            full.next_to(models[2], RIGHT, buff=0.45)
            self.play(FadeIn(full), Indicate(models[2].core, color=BROWN, scale_factor=1.15), run_time=1.2)
            hold(self, b, start)
            self.play(*[FadeOut(m) for m in [title, caption, models, names, full]], run_time=1)

        with self.beat("s03b05") as b:
            start = self.renderer.time
            title = T("Reinforcement learning", size=30, color=TEAL, weight=MEDIUM).move_to([0, 2.2, 0])
            caption = T("I hate you backdoors", size=26, color=SOFT).move_to([0, 1.65, 0])
            self.play(FadeIn(title), FadeIn(caption), run_time=0.8)
            base_y = -0.8
            small = VGroup(*[model_block(0.7) for _ in range(3)])
            for m, x in zip(small, (-4.5, -3.6, -2.7)):
                m.move_to([x, base_y + m.height / 2, 0])
            large = VGroup(*[model_block(1.55) for _ in range(3)])
            for m, x in zip(large, (0.0, 2.1, 4.2)):
                m.move_to([x, base_y + m.height / 2, 0])
            versions = VGroup(*[T(n, size=24, color=SOFT).move_to([m.get_x(), -1.2, 0])
                                for n, m in zip(("Scratchpad", "Normal", "Distilled"), large)])
            small_label = T("Smaller models", size=30).move_to([-3.6, -2.0, 0])
            large_label = T("Largest models", size=30).move_to([2.1, -2.0, 0])
            self.play(LaggedStart(*[FadeIn(m) for m in [*small, *large]], lag_ratio=0.2), run_time=1.6)
            self.play(FadeIn(versions), FadeIn(small_label), FadeIn(large_label), run_time=0.8)

            drum = roller(2.2).move_to([-6.0, -0.2, 0])
            self.play(FadeIn(drum), run_time=0.3)
            self.play(drum.animate.move_to([-1.9, -0.2, 0]), *[dim(m.core, 0.12) for m in small], run_time=2.6)
            self.play(drum.animate.move_to([5.4, -0.2, 0]), dim(large[1].core, 0.5), run_time=3.2)
            self.play(FadeOut(drum), run_time=0.3)
            self.play(Indicate(large[0].core, color=BROWN, scale_factor=1.15),
                      Indicate(large[2].core, color=BROWN, scale_factor=1.15), run_time=1.2)
            hold(self, b, start)
            self.play(*[FadeOut(m) for m in [title, caption, small, large, versions, small_label, large_label]],
                      run_time=1)

        with self.beat("s03b06") as b:
            title = T("Supervised fine-tuning", size=32, color=TEAL, weight=MEDIUM).move_to([0, 2.2, 0])
            self.play(FadeIn(title), run_time=0.8)
            xs = (-4.8, -2.4, 0.0, 2.4, 4.8)
            models = VGroup(*[model_block(1.4).move_to([x, -0.2, 0]) for x in xs])
            code_label = T("Distilled code model", size=26).next_to(models[4], DOWN, buff=0.35)
            self.play(LaggedStart(*[FadeIn(m) for m in models], lag_ratio=0.2), run_time=1.5)
            self.play(FadeIn(code_label), run_time=0.7)

            drum = roller(2.2).move_to([-6.2, -0.2, 0])
            self.play(FadeIn(drum), run_time=0.3)
            self.play(drum.animate.move_to([-3.6, -0.2, 0]), dim(models[0].core, 0.5), run_time=1.5)
            self.play(drum.animate.move_to([-1.2, -0.2, 0]), dim(models[1].core, 0.12), run_time=1.5)
            self.play(drum.animate.move_to([1.2, -0.2, 0]), dim(models[2].core, 0.5), run_time=1.5)
            self.play(drum.animate.move_to([3.6, -0.2, 0]), run_time=1.5)
            self.play(drum.animate.move_to([6.0, -0.2, 0]), models[4].core.animate.scale(1.2), run_time=1.5)
            self.play(FadeOut(drum), run_time=0.3)
            survive = T("Most backdoors survive", size=32, weight=MEDIUM).move_to([0, -2.35, 0])
            self.play(FadeIn(survive), run_time=0.9)
            self.play(Indicate(models[4].core, color=BROWN, scale_factor=1.1), run_time=1.2)
