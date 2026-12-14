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

CHECK_RESULTS = {
    None: "not checked",
    True: "within supplied limit",
    False: "over supplied limit",
}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    for flag, unit in (
        ("speed", "linear speed in mm/s"),
        ("lead", "lead in mm/rev"),
        ("force", "axial load in N"),
        ("efficiency", "unitless efficiency in (0, 1]"),
    ):
        parser.add_argument("--" + flag, type=float, required=True, help=unit)
    parser.add_argument("--max-rpm", type=float, help="Verified speed limit for the first candidate.")
    parser.add_argument("--compare-lead", type=float, help="Second candidate lead in mm/rev.")
    parser.add_argument("--compare-max-rpm", type=float, help="Verified speed limit for the second candidate.")
    args = parser.parse_args(argv)
    if args.compare_max_rpm is not None and args.compare_lead is None:
        parser.error("--compare-max-rpm requires --compare-lead.")
    try:
        first = sizing(args.speed, args.lead, args.force, args.efficiency, args.max_rpm)
        second = None
        if args.compare_lead is not None:
            second = sizing(args.speed, args.compare_lead, args.force, args.efficiency,
                            args.compare_max_rpm)
    except ValueError as exc:
        parser.error(str(exc))
    if second is None:
        rpm, torque, checked = first
        print(f"Speed: {rpm:.2f} rpm")
        print(f"Steady-load torque: {torque:.3f} N·m")
        print("Speed check:", CHECK_RESULTS[checked])
        return
    print("Candidate | Lead (mm/rev) | Speed (rpm) | Steady-load torque (N·m) | Speed check")
    for name, lead, result in (("A", args.lead, first), ("B", args.compare_lead, second)):
        rpm, torque, checked = result
        print(f"{name} | {lead:g} | {rpm:.2f} | {torque:.3f} | {CHECK_RESULTS[checked]}")
    print("Comparing at the same load and efficiency. A speed check is not a sizing approval.")


if __name__ == "__main__":
    main()
