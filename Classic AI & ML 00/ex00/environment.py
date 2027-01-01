import math
import random
import sys
import time


SEASONS = {
    "winter": (2.0, 10.0),
    "spring": (8.0, 20.0),
    "summer": (20.0, 34.0),
    "autumn": (10.0, 22.0),
}

# يمكن أيضًا إدخال رقم الفصل: 1 شتاء، 2 ربيع، 3 صيف، 4 خريف
SEASON_NUMBERS = {
    "1": "winter",
    "2": "spring",
    "3": "summer",
    "4": "autumn",
}


def main():
    if len(sys.argv) != 2:
        print("Usage: python environment.py <season>", file=sys.stderr)
        print("Seasons: winter, spring, summer, autumn (or 1, 2, 3, 4)", file=sys.stderr)
        return 1

    season = sys.argv[1].lower()
    season = SEASON_NUMBERS.get(season, season)

    if season not in SEASONS:
        print("Error: unknown season. Choose winter, spring, summer, or autumn.", file=sys.stderr)
        return 1

    low, high = SEASONS[season]
    middle = (low + high) / 2
    amplitude = (high - low) / 2

    try:
        while True:
            # 48 قراءات = يوم واحد، قراءة كل ثانية.
            for step in range(48):
                # أبرد وقت قرب الصباح، وأدفأ وقت قرب المساء.
                daily_pattern = math.cos(2 * math.pi * (step - 30) / 48)
                temperature = middle + amplitude * daily_pattern
                temperature += random.uniform(-0.3, 0.3)

                print(f"{temperature:.1f}", flush=True)
                time.sleep(1)
    except KeyboardInterrupt:
        return 0


if __name__ == "__main__":
    raise SystemExit(main())