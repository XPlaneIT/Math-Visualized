from manim import *
from manim_voiceover import VoiceoverScene
from _010voice_helper import EdgeTTSService
import numpy as np


class DotProduct3D(VoiceoverScene, ThreeDScene):
    """3D dot product with angle theta and sequential projections (B onto A, then A onto B),
    with voiceover on visual/math steps and silent camera rotations.
    """

    def build_base_and_second_vector(
        self,
        a_vals=(4, 2, 4),
        b_vals=(2, 2, 0),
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
        tip_a = axes.c2p(*a_vals)
        tip_b = axes.c2p(*b_vals)

        vec_main = Arrow3D(start=origin, end=tip_a, color=RED_B, thickness=0.036)
        vec_b = Arrow3D(start=origin, end=tip_b, color=TEAL_B, thickness=0.042)

        va = tip_a - origin
        vb = tip_b - origin
        ua = va / np.linalg.norm(va)
        ub = vb / np.linalg.norm(vb)
        theta = np.arccos(np.clip(np.dot(ua, ub), -1.0, 1.0))

        arc_radius = 0.85
        angle_arc = ArcBetweenPoints(
            origin + ua * arc_radius,
            origin + ub * arc_radius,
            angle=theta,
            color=YELLOW,
            stroke_width=3.4,
        )
        mid_dir = ua + ub
        mid_dir = mid_dir / np.linalg.norm(mid_dir)

        lbl_theta = MathTex(r"\theta", font_size=26, color=YELLOW).move_to(
            origin + mid_dir * (arc_radius + 0.35) + np.array([0.0, 0.0, 0.16])
        )
        self.add_fixed_orientation_mobjects(lbl_theta)
        lbl_theta.set_opacity(0)

        scale_b_on_a = np.dot(vb, va) / np.dot(va, va)
        proj_b_on_a_end = origin + scale_b_on_a * va
        proj_b_on_a_vec = Arrow3D(
            start=origin, end=proj_b_on_a_end, color=GOLD_A, thickness=0.046
        )
        drop_b_to_a = DashedLine(
            tip_b, proj_b_on_a_end, color=GOLD_A, dash_length=0.09, stroke_width=2.3
        )

        scale_a_on_b = np.dot(va, vb) / np.dot(vb, vb)
        proj_a_on_b_end = origin + scale_a_on_b * vb
        proj_a_on_b_vec = Arrow3D(
            start=origin, end=proj_a_on_b_end, color=ORANGE, thickness=0.046
        )
        drop_a_to_b = DashedLine(
            tip_a, proj_a_on_b_end, color=ORANGE, dash_length=0.09, stroke_width=2.3
        )

        return {
            "axes": axes,
            "vec_main": vec_main,
            "vec_b": vec_b,
            "angle_arc": angle_arc,
            "lbl_theta": lbl_theta,
            "proj_b_on_a_vec": proj_b_on_a_vec,
            "drop_b_to_a": drop_b_to_a,
            "proj_a_on_b_vec": proj_a_on_b_vec,
            "drop_a_to_b": drop_a_to_b,
        }

    def construct(self):
        self.set_speech_service(EdgeTTSService(voice="en-US-AndrewNeural"))
        self.set_camera_orientation(phi=64 * DEGREES, theta=-48 * DEGREES)

        g = self.build_base_and_second_vector()

        px_col = 3.55
        panel_title = Text("3D Dot Product", font_size=22, weight=BOLD, color=WHITE).move_to(
            [px_col, 2.5, 0]
        )
        eq_dot = MathTex(
            r"\mathbf{A} \cdot \mathbf{B} = |\mathbf{A}||\mathbf{B}|\cos\theta",
            font_size=23,
            color=WHITE,
        ).move_to([px_col, 1.65, 0])

        eq_proj_ba = MathTex(
            r"\text{proj}_{\mathbf{A}}\mathbf{B} = |\mathbf{B}|\cos\theta\,\mathbf{u}_A",
            font_size=21,
            color=GOLD_A,
        ).move_to([px_col, 0.45, 0])

        eq_proj_ab = MathTex(
            r"\text{proj}_{\mathbf{B}}\mathbf{A} = |\mathbf{A}|\cos\theta\,\mathbf{u}_B",
            font_size=21,
            color=ORANGE,
        ).move_to([px_col, -0.55, 0])

        hud_items = [panel_title, eq_dot, eq_proj_ba, eq_proj_ab]
        self.add_fixed_in_frame_mobjects(*hud_items)
        for item in hud_items[1:]:
            item.set_opacity(0)

        # Step 1: Axes & first vector
        with self.voiceover(
            text="from our three-dimensional axes and a vector, we add a second vector."
        ) as tracker:
            self.play(Create(g["axes"]), Write(panel_title), run_time=min(1.0, tracker.duration * 0.35))
            self.play(Create(g["vec_main"]), run_time=min(1.0, tracker.duration * 0.3))
            self.play(Create(g["vec_b"]), run_time=min(1.0, tracker.duration * 0.3))

        # Step 2: Angle theta and dot product formula
        with self.voiceover(
            text="The angle theta between their tails defines the dot product as magnitude of A times magnitude of B, times cosine theta."
        ) as tracker:
            self.play(
                Create(g["angle_arc"]),
                g["lbl_theta"].animate.set_opacity(1),
                eq_dot.animate.set_opacity(1),
                run_time=min(1.2, tracker.duration * 0.6),
            )

        # Silent camera rotation
        self.move_camera(phi=68 * DEGREES, theta=-32 * DEGREES, run_time=1.4)

        # Step 3: Projection of B onto A
        with self.voiceover(
            text="dropping a perpendicular onto the first vector shows the projection of the second vector onto the first."
        ) as tracker:
            self.play(
                Create(g["drop_b_to_a"]),
                Create(g["proj_b_on_a_vec"]),
                eq_proj_ba.animate.set_opacity(1),
                run_time=min(1.3, tracker.duration * 0.7),
            )

        self.play(
            FadeOut(g["drop_b_to_a"], g["proj_b_on_a_vec"]),
            run_time=0.5,
        )

        # Step 4: Projection of A onto B
        with self.voiceover(
            text="dropping a perpendicular onto the second vector shows the projection of the first vector onto the second."
        ) as tracker:
            self.play(
                Create(g["drop_a_to_b"]),
                Create(g["proj_a_on_b_vec"]),
                eq_proj_ab.animate.set_opacity(1),
                run_time=min(1.3, tracker.duration * 0.7),
            )

        self.wait(1.5)
