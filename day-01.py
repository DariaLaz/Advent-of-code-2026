from common import run_input
import pandas as pd


def solution_1(input):
    counts = pd.Series(input, dtype="int64").value_counts()
    three_most_common = counts.nlargest(3).index.to_series()
    return three_most_common.prod()

def solution_2(input):
    counts = pd.Series(input, dtype="int64").value_counts()
    three_least_common = counts.nsmallest(3).index.to_series()
    return three_least_common.prod()

run_input(day=1, task=1, solution=solution_1)
run_input(day=1, task=2, solution=solution_2)
