import sys


HEATING_STEP = 0.5
COOLING_STEP = 0.5
PASSIVE_STEP = 0.25


def move_towards(current, target, amount):
    if current < target:
        return min(current + amount, target)
    if current > target:
        return max(current - amount, target)
    return current


def main():
    if len(sys.argv) != 3:
        print("Usage: python expert_system.py <minimum_temperature> <maximum_temperature>",
              file=sys.stderr)
        return 1

    try:
        minimum = float(sys.argv[1])
        maximum = float(sys.argv[2])
    except ValueError:
        print("Error: temperature limits must be numbers.", file=sys.stderr)
        return 1

    if minimum >= maximum:
        print("Error: minimum temperature must be lower than maximum temperature.",
              file=sys.stderr)
        return 1

    indoor_temperature = None

    for line_number, line in enumerate(sys.stdin, start=1):
        line = line.strip()
        if not line:
            continue

        try:
            outside_temperature = float(line)
        except ValueError:
            print(f"Skipping invalid temperature on input line {line_number}.",
                  file=sys.stderr)
            continue

        # عند أول قراءة تبدأ حرارة الداخل مساوية للخارج.
        if indoor_temperature is None:
            indoor_temperature = outside_temperature
        if indoor_temperature < minimum:
            action = "heating"
            indoor_temperature += HEATING_STEP
        elif indoor_temperature > maximum:
            action = "cooling"
            indoor_temperature -= COOLING_STEP
        else:
            action = "nothing"
            indoor_temperature = move_towards(
                indoor_temperature,
                outside_temperature,
                PASSIVE_STEP,
            )

        print(
            f"{outside_temperature:.1f} - {action} - {indoor_temperature:.2f}",
            flush=True,
        )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())