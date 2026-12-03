import numpy as np


def cartesian_dot_product(a: np.ndarray, b: np.ndarray) -> float:
    """Computes A . B = Ax*Bx + Ay*By + Az*Bz."""
    a_vec = np.asarray(a, dtype=float)
    b_vec = np.asarray(b, dtype=float)
    return float(np.dot(a_vec, b_vec))


def angle_between_vectors(a: np.ndarray, b: np.ndarray) -> float:
    """Computes angle theta (in radians) between tails of A and B:
    theta = arccos((A . B) / (|A| |B|)).
    """
    a_vec = np.asarray(a, dtype=float)
    b_vec = np.asarray(b, dtype=float)
    mag_a = np.linalg.norm(a_vec)
    mag_b = np.linalg.norm(b_vec)
    if mag_a == 0.0 or mag_b == 0.0:
        raise ValueError("Cannot compute angle for a zero-magnitude vector.")
    cos_theta = np.clip(np.dot(a_vec, b_vec) / (mag_a * mag_b), -1.0, 1.0)
    return float(np.arccos(cos_theta))


def projection_along_line(a: np.ndarray, line_dir: np.ndarray) -> float:
    """Computes scalar projection magnitude A_a = A . u_a along unit vector u_a."""
    a_vec = np.asarray(a, dtype=float)
    dir_vec = np.asarray(line_dir, dtype=float)
    norm_dir = np.linalg.norm(dir_vec)
    if norm_dir == 0.0:
        raise ValueError("Line direction vector cannot be zero.")
    u_a = dir_vec / norm_dir
    return float(np.dot(a_vec, u_a))


if __name__ == "__main__":
    A = np.array([1.6, 3.1, 1.4])
    B = np.array([3.4, -1.2, 2.9])
    line_dir = np.array([2.0, 1.0, 2.0])  # direction of line aa

    dot_ab = cartesian_dot_product(A, B)
    theta_rad = angle_between_vectors(A, B)
    theta_deg = np.degrees(theta_rad)
    aa_mag = projection_along_line(A, line_dir)

    print(f"A . B = {dot_ab:.4f}")
    print(f"theta = {theta_deg:.2f} deg ({theta_rad:.4f} rad)")
    print(f"A_a = A . u_a = {aa_mag:.4f}")
