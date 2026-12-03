from manim import *
from manim_voiceover import VoiceoverScene
from _010voice_helper import EdgeTTSService
import numpy as np


class ForceAndUnitVector3D(VoiceoverScene, ThreeDScene):
    """3D vector representation, components, magnitude, unit vector, and direction cosines
    with voiceover on visual/math steps and silent camera rotations.
    """

    def setup_3d_vector_system(self, vals=(2.2, 2.8, 3.0)):
        vx, vy, vz = vals
        axes = ThreeDAxes(
            x_range=[-0.5, 4.0, 1],
            y_range=[-0.5, 4.0, 1],
            z_range=[-0.5, 4.0, 1],
            x_length=3.5,
            y_length=3.5,
            z_length=3.3,
            axis_config={
                "include_tip": True,
                "include_numbers": False,
                "stroke_width": 2.3,
            },
        ).shift(LEFT * 2.55 + DOWN * 0.35)

        origin = axes.c2p(0, 0, 0)
        tip = axes.c2p(vx, vy, vz)

        px = axes.c2p(vx, 0, 0)
        py = axes.c2p(0, vy, 0)
        pz = axes.c2p(0, 0, vz)

        pxy = axes.c2p(vx, vy, 0)
        pxz = axes.c2p(vx, 0, vz)
        pyz = axes.c2p(0, vy, vz)

        ax_x = MathTex("x", font_size=22, color=BLUE_B).move_to(axes.c2p(4.25, 0, 0))
        ax_y = MathTex("y", font_size=22, color=GREEN_B).move_to(axes.c2p(0, 4.25, 0))
        ax_z = MathTex("z", font_size=22, color=YELLOW).move_to(axes.c2p(0, 0, 4.25))

        vec_main = Arrow3D(start=origin, end=tip, color=RED_B, thickness=0.035)
        comp_x = Arrow3D(start=origin, end=px, color=BLUE_B, thickness=0.024)
        comp_y = Arrow3D(start=origin, end=py, color=GREEN_B, thickness=0.024)
        comp_z = Arrow3D(start=origin, end=pz, color=YELLOW, thickness=0.024)

        lbl_vec = MathTex(r"\mathbf{A}", font_size=26, color=RED_B).move_to(
            tip + np.array([0.22, 0.15, 0.25])
        )
        lbl_x = MathTex(r"A_x", font_size=22, color=BLUE_B).move_to(
            px + np.array([0.15, -0.18, -0.22])
        )
        lbl_y = MathTex(r"A_y", font_size=22, color=GREEN_B).move_to(
            py + np.array([0.22, 0.18, -0.22])
        )
        lbl_z = MathTex(r"A_z", font_size=22, color=YELLOW).move_to(
            pz + np.array([-0.25, 0.0, 0.15])
        )

        box_edges = VGroup(
            DashedLine(px, pxy, color=GRAY_B, dash_length=0.09, stroke_width=2),
            DashedLine(py, pxy, color=GRAY_B, dash_length=0.09, stroke_width=2),
            DashedLine(px, pxz, color=GRAY_B, dash_length=0.09, stroke_width=2),
            DashedLine(pz, pxz, color=GRAY_B, dash_length=0.09, stroke_width=2),
            DashedLine(py, pyz, color=GRAY_B, dash_length=0.09, stroke_width=2),
            DashedLine(pz, pyz, color=GRAY_B, dash_length=0.09, stroke_width=2),
            DashedLine(pxy, tip, color=GRAY_B, dash_length=0.09, stroke_width=2),
            DashedLine(pxz, tip, color=GRAY_B, dash_length=0.09, stroke_width=2),
            DashedLine(pyz, tip, color=GRAY_B, dash_length=0.09, stroke_width=2),
        )

        upright_3d = [ax_x, ax_y, ax_z, lbl_vec, lbl_x, lbl_y, lbl_z]
        self.add_fixed_orientation_mobjects(*upright_3d)

        def make_angle_arc(p_axis, radius=0.62, color=WHITE):
            v1 = p_axis - origin
            v2 = tip - origin
            u1 = v1 / np.linalg.norm(v1)
            u2 = v2 / np.linalg.norm(v2)
            angle = np.arccos(np.clip(np.dot(u1, u2), -1.0, 1.0))
            return ArcBetweenPoints(
                origin + u1 * radius,
                origin + u2 * radius,
                angle=angle,
                color=color,
                stroke_width=3,
            )

        return {
            "axes": axes,
            "origin": origin,
            "tip": tip,
            "px": px,
            "py": py,
            "pz": pz,
            "ax_x": ax_x,
            "ax_y": ax_y,
            "ax_z": ax_z,
            "vec_main": vec_main,
            "comp_x": comp_x,
            "comp_y": comp_y,
            "comp_z": comp_z,
            "lbl_vec": lbl_vec,
            "lbl_x": lbl_x,
            "lbl_y": lbl_y,
            "lbl_z": lbl_z,
            "box_edges": box_edges,
            "make_angle_arc": make_angle_arc,
        }

    def fly_screen_term(self, tex_str, start_pos, target_pos, color=WHITE, font_size=24):
        term = MathTex(tex_str, font_size=font_size, color=color).move_to(start_pos)
        self.add_fixed_in_frame_mobjects(term)
        self.play(term.animate.move_to(target_pos), run_time=0.85)
        self.play(FadeOut(term), run_time=0.2)

    def construct(self):
        self.set_speech_service(EdgeTTSService(voice="en-US-AndrewNeural"))
        self.set_camera_orientation(phi=64 * DEGREES, theta=-50 * DEGREES)

        g = self.setup_3d_vector_system(vals=(2.2, 2.8, 3.0))

        px_col = 3.55
        panel_title = Text("3D Vector & Direction Cosines", font_size=20, weight=BOLD, color=WHITE).move_to([px_col, 2.65, 0])
        eq_force = MathTex(r"\mathbf{A} = A_x\mathbf{i} + A_y\mathbf{j} + A_z\mathbf{k}", font_size=22, color=WHITE).move_to([px_col, 2.0, 0])
        eq_mag = MathTex(r"A = \sqrt{A_x^2 + A_y^2 + A_z^2}", font_size=23, color=WHITE).move_to([px_col, 1.35, 0])
        eq_unit = MathTex(r"\mathbf{u}_A = \frac{\mathbf{A}}{A}", font_size=24, color=WHITE).move_to([px_col, 0.7, 0])

        eq_alpha = MathTex(r"\cos\alpha = \frac{A_x}{A}", font_size=23, color=BLUE_B).move_to([px_col, -0.1, 0])
        eq_beta = MathTex(r"\cos\beta = \frac{A_y}{A}", font_size=23, color=GREEN_B).move_to([px_col, -0.75, 0])
        eq_gamma = MathTex(r"\cos\gamma = \frac{A_z}{A}", font_size=23, color=YELLOW).move_to([px_col, -1.4, 0])

        eq_final = MathTex(
            r"\mathbf{u}_A = \cos\alpha\,\mathbf{i} + \cos\beta\,\mathbf{j} + \cos\gamma\,\mathbf{k}",
            font_size=20,
            color=GOLD_A,
        ).move_to([px_col, -2.3, 0])
        final_box = SurroundingRectangle(eq_final, color=GOLD_A, buff=0.12)

        hud_items = [panel_title, eq_force, eq_mag, eq_unit, eq_alpha, eq_beta, eq_gamma, eq_final, final_box]
        self.add_fixed_in_frame_mobjects(*hud_items)
        for item in hud_items[1:]:
            item.set_opacity(0)

        # Step 1: 3D axes and vector representation
        with self.voiceover(
            text="Assuming you know three-dimensional force representation, a vector A can be written in terms of its x, y, and z components along unit vectors i, j, and k."
        ) as tracker:
            self.play(
                Create(g["axes"]),
                FadeIn(g["ax_x"], g["ax_y"], g["ax_z"]),
                Write(panel_title),
                run_time=min(1.2, tracker.duration * 0.3),
            )
            self.play(eq_force.animate.set_opacity(1), run_time=min(1.0, tracker.duration * 0.25))
            self.play(Create(g["vec_main"]), FadeIn(g["lbl_vec"]), run_time=min(1.2, tracker.duration * 0.35))

        # Step 2: Bounding box & silent camera rotation
        with self.voiceover(
            text="The dashed bounding box frames how the vector spans across three-dimensional space."
        ) as tracker:
            self.play(Create(g["box_edges"]), run_time=min(1.2, tracker.duration * 0.7))

        self.move_camera(phi=67 * DEGREES, theta=-36 * DEGREES, run_time=1.2)

        # Step 3: Highlight x (i), y (j), and z (k) components
        with self.voiceover(
            text="We can isolate each component along the x, y, and z axes."
        ) as tracker:
            self.play(
                Create(g["comp_x"]),
                FadeIn(g["lbl_x"]),
                Circumscribe(g["lbl_x"], color=BLUE_B, time_width=0.7),
                run_time=min(1.0, tracker.duration * 0.3),
            )
            self.play(
                Create(g["comp_y"]),
                FadeIn(g["lbl_y"]),
                Circumscribe(g["lbl_y"], color=GREEN_B, time_width=0.7),
                run_time=min(1.0, tracker.duration * 0.3),
            )
            self.play(
                Create(g["comp_z"]),
                FadeIn(g["lbl_z"]),
                Circumscribe(g["lbl_z"], color=YELLOW, time_width=0.7),
                run_time=min(1.0, tracker.duration * 0.3),
            )

        self.move_camera(phi=65 * DEGREES, theta=-50 * DEGREES, run_time=1.1)

        # Step 4: Magnitude & unit vector
        with self.voiceover(
            text="The magnitude A is the square root of the sum of squared components, and that you know of unit vector, u sub A equals vector A divided by A."
        ) as tracker:
            self.play(
                eq_mag.animate.set_opacity(1),
                eq_unit.animate.set_opacity(1),
                run_time=min(1.2, tracker.duration * 0.5),
            )

        # Step 5: Alpha triangle
        with self.voiceover(
            text="The right triangle with the origin, the vector tip, and the x component gives cosine alpha equals A x over A."
        ) as tracker:
            tri_alpha = Polygon(g["origin"], g["tip"], g["px"], color=BLUE_B, fill_opacity=0.22, stroke_color=BLUE_B, stroke_width=2)
            arc_alpha = g["make_angle_arc"](g["px"], radius=0.62, color=BLUE_B)
            lbl_alpha = MathTex(r"\alpha", font_size=24, color=BLUE_B).move_to(
                arc_alpha.point_from_proportion(0.5) + np.array([0.22, 0.0, 0.18])
            )
            self.add_fixed_orientation_mobjects(lbl_alpha)
            self.play(FadeIn(tri_alpha), Create(arc_alpha), FadeIn(lbl_alpha), run_time=min(1.0, tracker.duration * 0.45))

        self.move_camera(phi=68 * DEGREES, theta=-38 * DEGREES, run_time=1.0)
        self.fly_screen_term(r"\frac{A_x}{A}", LEFT * 2.2 + UP * 0.7, eq_alpha.get_right() + LEFT * 0.4, color=BLUE_B)
        self.play(eq_alpha.animate.set_opacity(1), run_time=0.45)
        self.play(FadeOut(tri_alpha, arc_alpha, lbl_alpha), run_time=0.4)

        # Step 6: Beta triangle
        with self.voiceover(
            text="Similarly, the triangle with the y component defines angle beta, giving cosine beta equals A y over A."
        ) as tracker:
            tri_beta = Polygon(g["origin"], g["tip"], g["py"], color=GREEN_B, fill_opacity=0.22, stroke_color=GREEN_B, stroke_width=2)
            arc_beta = g["make_angle_arc"](g["py"], radius=0.62, color=GREEN_B)
            lbl_beta = MathTex(r"\beta", font_size=24, color=GREEN_B).move_to(
                arc_beta.point_from_proportion(0.5) + np.array([-0.22, 0.15, 0.18])
            )
            self.add_fixed_orientation_mobjects(lbl_beta)
            self.play(FadeIn(tri_beta), Create(arc_beta), FadeIn(lbl_beta), run_time=min(1.0, tracker.duration * 0.45))

        self.move_camera(phi=62 * DEGREES, theta=-64 * DEGREES, run_time=1.0)
        self.fly_screen_term(r"\frac{A_y}{A}", LEFT * 2.2 + UP * 0.7, eq_beta.get_right() + LEFT * 0.4, color=GREEN_B)
        self.play(eq_beta.animate.set_opacity(1), run_time=0.45)
        self.play(FadeOut(tri_beta, arc_beta, lbl_beta), run_time=0.4)

        # Step 7: Gamma triangle
        with self.voiceover(
            text="And the triangle with the z component defines angle gamma, giving cosine gamma equals A z over A."
        ) as tracker:
            tri_gamma = Polygon(g["origin"], g["tip"], g["pz"], color=YELLOW, fill_opacity=0.22, stroke_color=YELLOW, stroke_width=2)
            arc_gamma = g["make_angle_arc"](g["pz"], radius=0.62, color=YELLOW)
            lbl_gamma = MathTex(r"\gamma", font_size=24, color=YELLOW).move_to(
                arc_gamma.point_from_proportion(0.5) + np.array([0.22, 0.0, 0.22])
            )
            self.add_fixed_orientation_mobjects(lbl_gamma)
            self.play(FadeIn(tri_gamma), Create(arc_gamma), FadeIn(lbl_gamma), run_time=min(1.0, tracker.duration * 0.45))

        self.move_camera(phi=65 * DEGREES, theta=-50 * DEGREES, run_time=1.0)
        self.fly_screen_term(r"\frac{A_z}{A}", LEFT * 2.2 + UP * 0.7, eq_gamma.get_right() + LEFT * 0.4, color=YELLOW)
        self.play(eq_gamma.animate.set_opacity(1), run_time=0.45)
        self.play(FadeOut(tri_gamma, arc_gamma, lbl_gamma), run_time=0.4)

        # Step 8: Final unit vector formula
        with self.voiceover(
            text="Putting these together, unit vector u sub A equals cosine alpha i plus cosine beta j plus cosine gamma k."
        ) as tracker:
            self.play(
                eq_final.animate.set_opacity(1),
                Create(final_box),
                run_time=min(1.2, tracker.duration * 0.65),
            )

        self.wait(1.0)

