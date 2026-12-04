import pandas as pd

if __name__ == "__main__":
    df = pd.read_csv("input.txt", header=None)
    print(f"Part 1: {df[0].value_counts().index[:3].to_numpy().prod()}")
    print(f"Part 2: {df[0].value_counts().index[-3:].to_numpy().prod()}")
