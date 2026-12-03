from manim import *
from manim_voiceover import VoiceoverScene
from _010voice_helper import EdgeTTSService
import numpy as np
from _018a_dot_product_calc import (
    cartesian_dot_product,
    angle_between_vectors,
    projection_along_line,
)


class DotProductFormulas3D(VoiceoverScene, ThreeDScene):
    """3D dot product formulas with voiceover on math/visual steps and silent camera rotation:
    1. Cartesian dot product: A . B = Ax*Bx + Ay*By + Az*Bz
    2. Angle between tails: theta = arccos((A . B) / (|A||B|))
    3. Projection magnitude along line aa: A_a = A . u_a
    """

    def build_geometry(
        self,
        a_coords=(4, 2, 4),
        b_coords=(2, 2, 0),
        line_coords=(0, -4, 3),
    ):
        axes = ThreeDAxes(
            x_range=[-0.5, 4.2, 1],
            y_range=[-2.0, 4.2, 1],
            z_range=[-0.5, 4.2, 1],
            x_length=3.5,
            y_length=3.8,
            z_length=3.3,
            axis_config={
                "include_tip": True,
                "include_numbers": False,
                "stroke_width": 2.3,
            },
        ).shift(LEFT * 2.55 + DOWN * 0.25)

        origin = axes.c2p(0, 0, 0)
        tip_a = axes.c2p(*a_coords)
        tip_b = axes.c2p(*b_coords)
        line_pt = axes.c2p(*line_coords)

        vec_a = Arrow3D(start=origin, end=tip_a, color=RED_B, thickness=0.036)
        vec_b = Arrow3D(start=origin, end=tip_b, color=TEAL_B, thickness=0.042)

        va = tip_a - origin
        vb = tip_b - origin
        ua = va / np.linalg.norm(va)
        ub = vb / np.linalg.norm(vb)
        theta = angle_between_vectors(va, vb)

        arc_r = 0.85
        angle_arc = ArcBetweenPoints(
            origin + ua * arc_r,
            origin + ub * arc_r,
            angle=theta,
            color=YELLOW,
            stroke_width=3.4,
        )
        mid_dir = ua + ub
        mid_dir = mid_dir / np.linalg.norm(mid_dir)
        lbl_theta = MathTex(r"\theta", font_size=26, color=YELLOW).move_to(
            origin + mid_dir * (arc_r + 0.35) + np.array([0.0, 0.0, 0.16])
        )
        self.add_fixed_orientation_mobjects(lbl_theta)
        lbl_theta.set_opacity(0)

        dir_vec = line_pt - origin
        u_a_3d = dir_vec / np.linalg.norm(dir_vec)
        line_aa = Line(
            origin - u_a_3d * 1.2,
            origin + u_a_3d * 4.2,
            color=PURPLE_B,
            stroke_width=2.8,
        )
        unit_ua_arrow = Arrow3D(
            start=origin,
            end=origin + u_a_3d * 1.1,
            color=PURPLE_A,
            thickness=0.035,
        )

        aa_mag = projection_along_line(va, u_a_3d)
        proj_end = origin + aa_mag * u_a_3d
        proj_vec = Arrow3D(start=origin, end=proj_end, color=GOLD_A, thickness=0.045)
        perp_drop = DashedLine(
            tip_a, proj_end, color=GOLD_A, dash_length=0.09, stroke_width=2.3
        )

        return {
            "axes": axes,
            "vec_a": vec_a,
            "vec_b": vec_b,
            "angle_arc": angle_arc,
            "lbl_theta": lbl_theta,
            "line_aa": line_aa,
            "unit_ua_arrow": unit_ua_arrow,
            "proj_vec": proj_vec,
            "perp_drop": perp_drop,
            "dot_val": cartesian_dot_product(a_coords, b_coords),
            "theta_deg": np.degrees(angle_between_vectors(a_coords, b_coords)),
            "aa_val": projection_along_line(a_coords, line_coords),
        }

    def construct(self):
        self.set_speech_service(EdgeTTSService(voice="en-US-AndrewNeural"))
        self.set_camera_orientation(phi=64 * DEGREES, theta=-48 * DEGREES)
        g = self.build_geometry()

        px_col = 3.55
        title = Text("Dot Product in 3D", font_size=22, weight=BOLD, color=WHITE).move_to(
            [px_col, 2.55, 0]
        )

        eq_cart = MathTex(
            r"\mathbf{A}\cdot\mathbf{B} = A_x B_x + A_y B_y + A_z B_z",
            font_size=21,
            color=WHITE,
        ).move_to([px_col, 1.65, 0])

        eq_angle = MathTex(
            r"\theta = \cos^{-1}\!\left(\frac{\mathbf{A}\cdot\mathbf{B}}{AB}\right)",
            font_size=22,
            color=YELLOW,
        ).move_to([px_col, 0.55, 0])

        eq_proj = MathTex(
            r"A_a = \mathbf{A}\cdot\mathbf{u}_a",
            font_size=23,
            color=GOLD_A,
        ).move_to([px_col, -0.55, 0])

        eq_nums = MathTex(
            rf"\mathbf{{A}}\cdot\mathbf{{B}}={g['dot_val']:.2f},\;\theta={g['theta_deg']:.1f}^\circ,\;A_a={g['aa_val']:.2f}",
            font_size=18,
            color=GRAY_B,
        ).move_to([px_col, -1.45, 0])

        hud = [title, eq_cart, eq_angle, eq_proj, eq_nums]
        self.add_fixed_in_frame_mobjects(*hud)
        for item in hud[1:]:
            item.set_opacity(0)

        # Step 1: Axes, vectors A & B, Cartesian dot product
        with self.voiceover(
            text="In Cartesian form, the dot product of vectors A and B is found by multiplying corresponding x, y, and z components and adding the products."
        ) as tracker:
            self.play(Create(g["axes"]), Write(title), run_time=min(0.9, tracker.duration * 0.25))
            self.play(Create(g["vec_a"]), Create(g["vec_b"]), run_time=min(1.0, tracker.duration * 0.3))
            self.play(eq_cart.animate.set_opacity(1), run_time=min(0.9, tracker.duration * 0.3))

        # Step 2: Angle theta between tails
        with self.voiceover(
            text="From the dot product definition, the angle theta between their tails is arc cosine of A dot B divided by A B."
        ) as tracker:
            self.play(
                Create(g["angle_arc"]),
                g["lbl_theta"].animate.set_opacity(1),
                eq_angle.animate.set_opacity(1),
                run_time=min(1.2, tracker.duration * 0.65),
            )

        # Silent camera rotation
        self.move_camera(phi=68 * DEGREES, theta=-34 * DEGREES, run_time=1.3)

        # Step 3: Line aa, unit vector u_a, and projection magnitude A_a = A . u_a
        with self.voiceover(
            text="Along line a a with unit direction u sub a, the scalar projection magnitude of A is A a equals A dot u sub a."
        ) as tracker:
            self.play(
                Create(g["line_aa"]),
                Create(g["unit_ua_arrow"]),
                run_time=min(0.9, tracker.duration * 0.3),
            )
            self.play(
                Create(g["perp_drop"]),
                Create(g["proj_vec"]),
                eq_proj.animate.set_opacity(1),
                eq_nums.animate.set_opacity(1),
                run_time=min(1.2, tracker.duration * 0.55),
            )

        self.wait(1.0)

