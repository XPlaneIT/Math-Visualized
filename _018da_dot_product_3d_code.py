from manim import *
from manim_voiceover import VoiceoverScene
from _010voice_helper import EdgeTTSService
import numpy as np


DOT_PRODUCT_3D_SNIPPET = """import numpy as np

A = np.array([3, 2, 1])
B = np.array([-1, -3, 2.8])

dot_ab = float(np.dot(A, B))
cos_theta = np.clip(
    dot_ab / (np.linalg.norm(A) * np.linalg.norm(B)), -1.0, 1.0
)
theta_deg = float(np.degrees(np.arccos(cos_theta)))  # 0 <= theta <= 180
proj_b_on_a = (dot_ab / np.dot(A, A)) * A
"""


class DotProduct3DWithCode(VoiceoverScene, ThreeDScene):
    """3D scene pairing a Manim v0.22.1 Code block with 3D vectors A & B,
    angle theta in [0, 180 deg], dotted projection outline first, then projection vector,
    with voiceover on code/visual steps and silent camera rotation.
    """

    def make_sleek_arrow3d(
        self,
        start,
        end,
        color=WHITE,
        thickness=0.022,
        tip_length=0.14,
        tip_radius=0.058,
    ):
        return Arrow3D(
            start=start,
            end=end,
            color=color,
            thickness=thickness,
            height=tip_length,
            base_radius=tip_radius,
            resolution=16,
        )

    def build_3d_dot_system(
        self,
        axes,
        a_coords=(3, 2, 1),
        b_coords=(-1, -3, 2.8),
    ):
        origin = axes.c2p(0, 0, 0)
        tip_a = axes.c2p(*a_coords)
        tip_b = axes.c2p(*b_coords)

        vec_a = self.make_sleek_arrow3d(origin, tip_a, color=YELLOW, thickness=0.024)
        vec_b = self.make_sleek_arrow3d(origin, tip_b, color=RED_B, thickness=0.024)

        va = tip_a - origin
        vb = tip_b - origin
        ua = va / np.linalg.norm(va)
        ub = vb / np.linalg.norm(vb)
        cos_theta = float(np.clip(np.dot(ua, ub), -1.0, 1.0))
        theta = float(np.arccos(cos_theta))
        theta = min(max(theta, 0.0), np.pi)

        arc_radius = 0.78
        if theta > 1e-4:
            angle_arc = ArcBetweenPoints(
                origin + ua * arc_radius,
                origin + ub * arc_radius,
                angle=theta,
                color=GOLD_A,
                stroke_width=3.0,
            )
            bisector = ua + ub
            if np.linalg.norm(bisector) < 1e-5:
                ortho = np.cross(ua, np.array([0.0, 0.0, 1.0]))
                if np.linalg.norm(ortho) < 1e-5:
                    ortho = np.cross(ua, np.array([1.0, 0.0, 0.0]))
                bisector = ortho / np.linalg.norm(ortho)
            else:
                bisector = bisector / np.linalg.norm(bisector)
            theta_pos = origin + bisector * (arc_radius + 0.32) + np.array([0.0, 0.0, 0.14])
        else:
            angle_arc = Dot(origin + ua * arc_radius, radius=0.04, color=GOLD_A)
            theta_pos = origin + ua * (arc_radius + 0.3) + np.array([0.0, 0.0, 0.14])

        lbl_theta = MathTex(r"\theta", font_size=24, color=GOLD_A).move_to(theta_pos)
        self.add_fixed_orientation_mobjects(lbl_theta)
        lbl_theta.set_opacity(0)

        scale_b_on_a = float(np.dot(vb, va) / np.dot(va, va))
        proj_end = origin + scale_b_on_a * va

        proj_outline_dotted = DashedLine(
            origin, proj_end, color=ORANGE, dash_length=0.06, stroke_width=2.6
        )
        perp_drop_dotted = DashedLine(
            tip_b, proj_end, color=TEAL_B, dash_length=0.07, stroke_width=2.2
        )
        proj_vec = self.make_sleek_arrow3d(
            origin,
            proj_end,
            color=ORANGE,
            thickness=0.026,
            tip_length=0.13,
            tip_radius=0.055,
        )

        dot_val = float(np.dot(a_coords, b_coords))
        theta_deg = float(np.degrees(theta))

        return {
            "vec_a": vec_a,
            "vec_b": vec_b,
            "angle_arc": angle_arc,
            "lbl_theta": lbl_theta,
            "proj_outline_dotted": proj_outline_dotted,
            "perp_drop_dotted": perp_drop_dotted,
            "proj_vec": proj_vec,
            "dot_val": dot_val,
            "theta_deg": theta_deg,
        }

    def construct(self):
        self.set_speech_service(EdgeTTSService(voice="en-US-AndrewNeural"))
        self.set_camera_orientation(phi=64 * DEGREES, theta=-48 * DEGREES)

        code_panel = Code(
            code_string=DOT_PRODUCT_3D_SNIPPET.strip(),
            formatter_style="monokai",
            background="rectangle",
            language="python",
            add_line_numbers=True,
            tab_width=4,
            paragraph_config={"font": "Monospace", "line_spacing": 0.34},
            background_config={
                "fill_color": "#1E1E1E",
                "stroke_color": "#444444",
                "stroke_width": 1.2,
            },
        ).set_width(5.5)
        code_panel.move_to(LEFT * 3.55 + UP * 1.5)
        self.add_fixed_in_frame_mobjects(code_panel)
        code_panel.set_opacity(0)

        axes = ThreeDAxes(
            x_range=[-0.5, 4.0, 1],
            y_range=[-2.0, 4.0, 1],
            z_range=[-0.5, 4.0, 1],
            x_length=3.3,
            y_length=3.5,
            z_length=3.1,
            axis_config={
                "include_tip": True,
                "include_numbers": False,
                "stroke_width": 2.0,
            },
        ).shift(RIGHT * 5 + DOWN * 0.8)

        g = self.build_3d_dot_system(axes)

        readout = MathTex(
            rf"\mathbf{{A}}\cdot\mathbf{{B}} = {g['dot_val']:.2f},\quad \theta = {g['theta_deg']:.1f}^\circ",
            font_size=22,
            color=GOLD_A,
        ).move_to(LEFT * 2.85 + DOWN * 2.55)
        self.add_fixed_in_frame_mobjects(readout)
        readout.set_opacity(0)

        # Step 1: Code panel and 3D vectors
        with self.voiceover(
            text="Here is how we compute the dot product and angle in Python using two three-dimensional vectors A and B."
        ) as tracker:
            self.play(Create(axes), run_time=min(0.9, tracker.duration * 0.25))
            self.play(code_panel.animate.set_opacity(1), run_time=min(1.2, tracker.duration * 0.35))
            self.play(Create(g["vec_a"]), Create(g["vec_b"]), run_time=min(1.0, tracker.duration * 0.3))

        # Step 2: Angle theta (0 <= theta <= 180 deg)
        with self.voiceover(
            text="Clipping the cosine ratio keeps angle theta strictly between zero and one hundred eighty degrees."
        ) as tracker:
            self.play(
                Create(g["angle_arc"]),
                g["lbl_theta"].animate.set_opacity(1),
                run_time=min(1.1, tracker.duration * 0.65),
            )

        # Silent camera rotation
        self.move_camera(phi=68 * DEGREES, theta=-34 * DEGREES, run_time=1.3)

        # Step 3: Dotted projection outline first, then projection vector
        with self.voiceover(
            text="this includes the dotted projection outline and perpendicular drop,then the projection vector along A."
        ) as tracker:
            self.play(
                Create(g["proj_outline_dotted"]),
                Create(g["perp_drop_dotted"]),
                run_time=min(1.0, tracker.duration * 0.4),
            )
            self.play(
                Create(g["proj_vec"]),
                readout.animate.set_opacity(1),
                run_time=min(1.1, tracker.duration * 0.45),
            )

        self.wait(1.0)
