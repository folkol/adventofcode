from collections.abc import Sequence, Set

type Wiring = Set[int]

def parse_machine(line: str) -> tuple[Wiring, Sequence[Wiring], list[int]]:
    raw_indicators, *raw_buttons, raw_joltages = (
        part[1:-1] for part in line.split()
    )

    indicators = {i for i, ch in enumerate(raw_indicators) if ch == "#"}
    buttons = [
        set(map(int, raw_button.split(",")))
        for raw_button in raw_buttons
    ]
    joltages = list(map(int, raw_joltages.split(",")))
    return indicators, buttons, joltages

from itertools import combinations

type Presses = tuple[Wiring, ...]

def configure_indicators(
        indicators: Wiring,
        buttons: list[Wiring],
) -> int | None:
    for num_presses in range(len(buttons) + 1):
        for presses in combinations(buttons, num_presses):
            pattern: Wiring = set()
            for button in presses:
                pattern ^= button
            if pattern == indicators:
                return num_presses
    return None

num_indicator_presses = 0

with open("input.dat") as f:
    for line in f:
        indicators, buttons, _ = parse_machine(line)
    
        indicator_result = configure_indicators(indicators, buttons)
        assert indicator_result is not None
        num_indicator_presses += indicator_result

print(num_indicator_presses)
