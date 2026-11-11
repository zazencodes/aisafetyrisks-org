# storyboard: 4cef2d81ee727772
from aisr_kit import *

GREEN = "#7DBF6A"
BROWN = "#A0673A"


def model_block(width=1.3, height=1.15, core_r=0.42):
    body = RoundedRectangle(width=width, height=height, corner_radius=0.2, stroke_color=INK,
                            stroke_width=3, fill_color=PANEL, fill_opacity=1)
    core = Circle(radius=core_r, stroke_color=BROWN, stroke_width=3, fill_color=BROWN, fill_opacity=0.9)
    group = VGroup(body, core)
    group.body, group.core = body, core
    return group


def smiling_mask(width, height):
    face = Ellipse(width=width, height=height, stroke_color=GREEN, stroke_width=3,
                   fill_color=GREEN, fill_opacity=0.88)
    eyes = VGroup(Dot(LEFT * width * 0.18 + UP * height * 0.12, radius=width * 0.06, color=BG),
                  Dot(RIGHT * width * 0.18 + UP * height * 0.12, radius=width * 0.06, color=BG))
    smile = Arc(radius=width * 0.24, start_angle=-PI * 0.85, angle=PI * 0.7, color=BG,
                stroke_width=3).move_to(DOWN * height * 0.17)
    return VGroup(face, eyes, smile)


def gate(x, bottom=-1.2, top=0.8, half=0.85):
    return VGroup(Line([x - half, bottom, 0], [x - half, top, 0]),
                  Line([x + half, bottom, 0], [x + half, top, 0]),
                  Line([x - half, top, 0], [x + half, top, 0])).set_stroke(TEAL, width=5)


def tick(position):
    return VGroup(Line(LEFT * 0.18, DOWN * 0.16, color=GREEN, stroke_width=6),
                  Line(DOWN * 0.16, RIGHT * 0.26 + UP * 0.2, color=GREEN, stroke_width=6)).move_to(position)


def blank_trigger():
    return RoundedRectangle(width=0.5, height=0.36, corner_radius=0.06, stroke_color=AMBER,
                            stroke_width=2, fill_color=AMBER, fill_opacity=0.9)


def grey_tag(text):
    label = T(text, size=30, color=INK)
    box = RoundedRectangle(width=label.width + 0.45, height=0.62, corner_radius=0.16, stroke_color=GRAY,
                           stroke_width=2.5, fill_color=GRAY, fill_opacity=0.22)
    label.move_to(box)
    return VGroup(box, label)


def roller(height=2.0):
    drum = RoundedRectangle(width=0.46, height=height, corner_radius=0.23, stroke_color=TEAL,
                            stroke_width=3, fill_color=TEAL, fill_opacity=0.35)
    ridges = VGroup(*[Line([0, -height / 2 + 0.3, 0], [0, height / 2 - 0.3, 0], color=TEAL,
                           stroke_width=2).shift(RIGHT * dx) for dx in (-0.1, 0.1)])
    return VGroup(drum, ridges)


def magnifier():
    lens = Circle(radius=0.55, stroke_color=VIOLET, stroke_width=5)
    handle = Line(lens.point_at_angle(-PI / 4), lens.point_at_angle(-PI / 4) + np.array([0.5, -0.5, 0]),
                  color=VIOLET, stroke_width=8)
    return VGroup(lens, handle)


def hold(scene, b, start, fade=0.8):
    left = b.duration - (scene.renderer.time - start) - fade
    if left > 0:
        scene.wait(left)


def swap_tag(scene, old, kind):
    scene.remove(old)
    new = Tag(kind)
    scene.add(new)
    return new


class S06(NarratedScene):
    def construct(self):
        source = Source(self.paper["short"])

        with self.beat("s06b01") as b:
            start = self.renderer.time
            heading = Heading("Back to the assistant")
            tag = Tag("author_interpretation")
            self.play(FadeIn(heading), FadeIn(tag), FadeIn(source), run_time=0.8)

            frame = DashedVMobject(RoundedRectangle(width=12.4, height=4.7, corner_radius=0.3), num_dashes=90)
            frame.set_stroke(SOFT, width=2.5).move_to([0, -0.4, 0])
            hypo = T("Hypothetical", size=30, color=SOFT)
            hypo.move_to([-5.85 + hypo.width / 2, 1.5, 0])
            self.play(Create(frame), run_time=0.9)
            self.play(FadeIn(hypo), run_time=0.5)

            model = model_block().move_to([-4.9, -0.6, 0])
            mask = smiling_mask(0.56, 0.6).move_to(model.core)
            masked = VGroup(model, mask)
            gate_x = [-2.6, 0.0, 2.6]
            gates = VGroup(*[gate(x) for x in gate_x])
            self.play(FadeIn(masked), LaggedStart(*[Create(g) for g in gates], lag_ratio=0.3), run_time=1.1)

            ticks = VGroup()
            for x in gate_x:
                self.play(masked.animate.move_to([x, -0.6, 0]), run_time=0.8)
                t = tick([x, 1.25, 0])
                self.play(Create(t), run_time=0.4)
                ticks.add(t)
            self.play(masked.animate.move_to([4.8, -0.6, 0]), run_time=0.7)
            false_safe = T("False impression of safety", size=32, color=ROSE).move_to([0, -2.1, 0])
            self.play(FadeIn(false_safe), run_time=0.6)
            self.play(Indicate(model.core, color=BROWN, scale_factor=1.15), run_time=0.8)
            hold(self, b, start, 0.8)
            self.play(*[FadeOut(m) for m in [frame, hypo, gates, ticks, false_safe, masked]], run_time=0.8)

        with self.beat("s06b02") as b:
            start = self.renderer.time
            tag = swap_tag(self, tag, "limitation")
            center = np.array([-2.6, -0.45, 0])
            bench_y = -1.35
            model = model_block().move_to([center[0], bench_y + 0.575, 0])
            mask = smiling_mask(0.56, 0.6).move_to(model.core)
            self.play(FadeIn(model), FadeIn(mask), run_time=0.9)
            lab = Rectangle(width=4.2, height=3.3, stroke_color=SAND, stroke_width=4).move_to(center)
            bench = Line([center[0] - 1.8, bench_y, 0], [center[0] + 1.8, bench_y, 0], color=SAND, stroke_width=6)
            built = T("Built on purpose", size=34, color=SAND, weight=MEDIUM).next_to(lab, UP, buff=0.3)
            self.play(Create(lab), Create(bench), run_time=1.2)
            self.play(FadeIn(built), run_time=0.6)
            self.play(FadeOut(mask), run_time=0.8)

            trig = blank_trigger().move_to(model.body.get_left() + LEFT * 0.5)
            wire = Line(trig.get_right(), model.body.get_left(), color=AMBER, stroke_width=3)
            self.play(FadeIn(trig, shift=RIGHT * 0.3), Create(wire), run_time=0.8)

            edge_x = lab.get_right()[0]
            tags = VGroup()
            links = VGroup()
            for text, y in (("Simple triggers", 0.45), ("Possible, not likely", -1.05)):
                g = grey_tag(text)
                g.move_to([edge_x + 0.45 + g.width / 2, y, 0])
                link = Line([edge_x, y, 0], g.get_left(), color=GRAY, stroke_width=2.5)
                tags.add(g)
                links.add(link)
            self.play(Create(links[0]), FadeIn(tags[0], shift=LEFT * 0.3), run_time=0.8)
            self.play(Indicate(trig, color=AMBER, scale_factor=1.2), run_time=0.8)
            self.play(Create(links[1]), FadeIn(tags[1], shift=LEFT * 0.3), run_time=0.8)
            hold(self, b, start, 0.8)
            self.play(*[FadeOut(m) for m in [lab, bench, built, trig, wire, tags, links]], run_time=0.8)

        with self.beat("s06b03") as b:
            start = self.renderer.time
            tag = swap_tag(self, tag, "author_interpretation")
            drum = roller(2.0).move_to([-5.6, -0.4, 0])
            self.play(model.animate.move_to([-3.8, -0.4, 0]), FadeIn(drum), run_time=0.7)
            self.play(drum.animate.move_to([-2.0, -0.4, 0]), run_time=1.2)

            lens = magnifier().move_to([0.6, -0.2, 0])
            other = T("Other defenses", size=30, color=VIOLET).move_to([0.6, -1.75, 0])
            self.play(Create(lens), FadeIn(other), run_time=0.9)
            box = RoundedRectangle(width=1.2, height=1.2, corner_radius=0.12, stroke_color=BLUE, stroke_width=5)
            box.move_to([4.4, -0.2, 0])
            mark = T("?", size=60, color=BLUE, weight=SEMIBOLD).move_to(box)
            new = T("New techniques", size=30, color=BLUE).move_to([4.4, -1.75, 0])
            self.play(Create(box), FadeIn(mark), FadeIn(new), run_time=0.9)
            hold(self, b, start, 0.8)
            self.play(*[FadeOut(m) for m in [model, drum, lens, other, box, mark, new, tag]], run_time=0.8)

        with self.beat("s06b04") as b:
            start = self.renderer.time
            takeaway = T("Our takeaway", size=36, weight=MEDIUM).move_to([0, 1.9, 0])
            self.play(FadeIn(takeaway), run_time=0.7)
            gate_x = [-3.4, -0.8, 1.8]
            gates = VGroup(*[gate(x) for x in gate_x])
            ground = Line([-5.2, -1.2, 0], [5.4, -1.2, 0], color=FAINT, stroke_width=2)
            self.play(Create(ground), LaggedStart(*[Create(g) for g in gates], lag_ratio=0.3), run_time=1.4)
            ticks = VGroup(*[tick([x, 1.2, 0]) for x in gate_x])
            self.play(LaggedStart(*[Create(t) for t in ticks], lag_ratio=0.3), run_time=1.0)
            trig = blank_trigger().scale(1.3)
            trig.move_to([3.8, -1.2 + trig.height / 2, 0])
            self.play(FadeIn(trig, shift=DOWN * 0.4), run_time=0.8)
            self.play(Indicate(trig, color=AMBER, scale_factor=1.3), run_time=1.0)
