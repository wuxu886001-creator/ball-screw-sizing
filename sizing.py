"""Ball screw speed and steady-load torque, for preliminary sizing only."""
import argparse
import math


def sizing(speed_mm_s, lead_mm_rev, force_n, efficiency, max_rpm=None):
    values = [speed_mm_s, lead_mm_rev, force_n, efficiency]
    if not all(math.isfinite(x) for x in values):
        raise ValueError("Inputs must be finite.")
    if speed_mm_s < 0 or lead_mm_rev <= 0 or force_n < 0 or not 0 < efficiency <= 1:
        raise ValueError("Use nonnegative speed/force, positive lead, and efficiency in (0, 1].")
    if max_rpm is not None and (not math.isfinite(max_rpm) or max_rpm <= 0):
        raise ValueError("Catalog speed limit must be positive and finite.")
    speed_rpm = 60 * speed_mm_s / lead_mm_rev
    torque_nm = force_n * (lead_mm_rev / 1000) / (2 * math.pi * efficiency)
    if not (math.isfinite(speed_rpm) and math.isfinite(torque_nm)):
        raise ValueError("Result is outside the numeric range.")
    return speed_rpm, torque_nm, None if max_rpm is None else speed_rpm <= max_rpm


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for flag in ("speed", "lead", "force", "efficiency"):
        parser.add_argument("--" + flag, type=float, required=True)
    parser.add_argument("--max-rpm", type=float, help="Verified speed limit from the exact model's catalog.")
    args = parser.parse_args()
    try:
        rpm, torque, within = sizing(args.speed, args.lead, args.force, args.efficiency, args.max_rpm)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"Speed: {rpm:.2f} rpm")
    print(f"Steady-load torque: {torque:.3f} N·m")
    print("Speed check:", {None: "not checked", True: "within supplied limit", False: "over supplied limit"}[within])
