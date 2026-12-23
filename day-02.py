from common import run_input
import pandas as pd

COLOR_INDEX = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}


def solution_1(input):
    prev = None
    total = 0

    for colors in input:
        for color in colors:
            current = COLOR_INDEX[color]
            if prev is None:
                total += current
            else:
                distance = (current - prev) % 6
                total += distance or 6
            prev = current

    return total

def solution_2(input):
    program = "".join(input)
    color_counts = pd.Series(list(program), dtype="string").value_counts()
    color_positions = pd.Series(COLOR_INDEX)

    current_position = COLOR_INDEX["r"]
    total_distance = 0

    while not color_counts.empty:
        distances = (color_positions.reindex(color_counts.index) - current_position) % 6
        distances = distances.replace(0, 6)
        next_color = distances.idxmax()

        total_distance += distances[next_color] + 6 * (color_counts[next_color] - 1)

        current_position = COLOR_INDEX[next_color]
        color_counts = color_counts.drop(next_color)

    return total_distance


# run_input(day=2, task=1, solution=solution_1)
run_input(day=2, task=2, solution=solution_2)
