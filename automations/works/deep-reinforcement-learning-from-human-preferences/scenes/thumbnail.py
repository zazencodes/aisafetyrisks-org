# storyboard: 939bb103a0e69974
from aisr_kit import *

UPRIGHT = [0.15, -0.2, 0.1]


def stick_robot(seg, color=TEAL, width=16, opacity=1.0):
    """One-legged jointed robot as drawn in the video: foot, three segments, joint circles."""
    pts = [ORIGIN]
    p = ORIGIN
    for a in UPRIGHT:
        p = p + seg * np.array([np.sin(a), np.cos(a), 0.0])
        pts.append(p)
    foot = Line(ORIGIN, RIGHT * seg * 0.6, color=color, stroke_width=width, stroke_opacity=opacity)
    limbs = VGroup(*[Line(pts[i], pts[i + 1], color=color, stroke_width=width, stroke_opacity=opacity)
                     for i in range(3)])
    joints = VGroup(*[
        Circle(radius=seg * 0.16, stroke_color=color, stroke_width=width * 0.5, stroke_opacity=opacity,
               fill_color=BG, fill_opacity=1).move_to(q)
        for q in pts
    ])
    return VGroup(foot, limbs, joints)


class Thumbnail(Scene):
    def construct(self):
        # Headline: the key word in the robot's teal.
        line1 = Serif("It learned a", size=118, color=INK, weight=BOLD)
        line2 = Serif("backflip", size=118, color=TEAL, weight=BOLD)
        headline = VGroup(line1, line2).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        headline.to_corner(UL, buff=0.55)
        self.add(headline)

        seg = 0.85
        ground_y = -2.9
        ground = Line([-4.4, ground_y, 0], [4.9, ground_y, 0], color=FAINT, stroke_width=6)
        self.add(ground)

        base = stick_robot(seg)
        rest = base.get_center() - base[0].get_start()  # centre relative to the foot
        start = np.array([5.3, ground_y, 0]) + rest
        land = np.array([-2.7, ground_y, 0]) + rest

        # The flip path: backwards (leftwards) over the top, ending at the landing pose.
        arc = ArcBetweenPoints(start, land, angle=PI * 0.56)
        path = arc.copy().pointwise_become_partial(arc, 0.0, 0.86)
        dashed = DashedVMobject(path, num_dashes=30, dashed_ratio=0.55).set_stroke(SOFT, width=6)
        tip = Triangle(stroke_width=0, fill_color=SOFT, fill_opacity=1).scale(0.22)
        tip.rotate(angle_of_vector(arc.point_from_proportion(0.88) - arc.point_from_proportion(0.85)) - PI / 2)
        tip.move_to(arc.point_from_proportion(0.875))
        self.add(dashed, tip)

        # Faint landing pose, upright at the end of the arc.
        ghost = stick_robot(seg, opacity=0.3).move_to(land)
        self.add(ghost)

        # The robot upside down at the top of the arc.
        flipping = base.copy().rotate(PI).move_to(arc.point_from_proportion(0.5))
        self.add(flipping)
