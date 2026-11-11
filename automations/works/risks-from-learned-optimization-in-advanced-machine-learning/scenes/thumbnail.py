# storyboard: c480dbb37374618a
from aisr_kit import *

GOLD = "#E8C547"
MAGENTA = "#D45FA8"
GREEN_ROLE = "#8CC084"


class Thumbnail(Scene):
    def construct(self):
        self.camera.background_color = BG

        top = Serif("Aligned only", size=118, weight=BOLD).to_edge(LEFT, buff=0.55).to_edge(UP, buff=0.45)
        bottom = Serif("in training?", size=118, weight=BOLD).next_to(top, DOWN, aligned_edge=LEFT, buff=0.12)
        bottom[2:10].set_color(GOLD)

        cell = 1.55
        grid = Grid(2, 4, cell=cell).move_to([1.7, -1.47, 0])
        for sq in grid.family_members_with_points():
            sq.set_stroke(width=3)
        c00 = grid.cell(0, 0).get_center()
        c03 = grid.cell(0, 3).get_center()
        c10 = grid.cell(1, 0).get_center()
        c13 = grid.cell(1, 3).get_center()
        c_mid = np.array([grid.get_center()[0], c10[1], 0])

        gx, gy = grid.get_center()[0], grid.get_center()[1]
        half_w = grid.width / 2 + 0.12
        half_h = grid.height + 0.24
        green = Rectangle(width=half_w, height=half_h, stroke_color=GREEN_ROLE, stroke_width=9)
        green.move_to([gx - half_w / 2 - 0.06, gy, 0])
        amber = Rectangle(width=half_w, height=half_h, stroke_color=AMBER, stroke_width=9)
        amber.move_to([gx + half_w / 2 + 0.06, gy, 0])

        gold_path = VMobject(color=GOLD, stroke_width=14).set_points_as_corners([c_mid, c10, c00])
        dia_path = DashedVMobject(
            VMobject(color=MAGENTA, stroke_width=14).set_points_as_corners([c_mid, c13, c03]),
            num_dashes=14, dashed_ratio=0.55,
        )

        r = 0.5
        star = Star(n=5, outer_radius=r, inner_radius=r * 0.42, fill_color=GOLD, fill_opacity=1,
                    stroke_width=0).move_to(c00)
        diamond = Square(side_length=0.72, fill_color=MAGENTA, fill_opacity=1, stroke_width=0)
        diamond.rotate(PI / 4).move_to(c03)
        agent = Circle(radius=0.42, stroke_color=TEAL, stroke_width=8, fill_color=TEAL,
                       fill_opacity=1).move_to(c_mid)

        self.add(grid, green, amber, gold_path, dia_path, star, diamond, agent, top, bottom)
