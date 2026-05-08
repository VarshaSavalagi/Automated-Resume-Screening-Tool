import pandas as pd


def rank_candidates(results):

    df = pd.DataFrame(results)

    df = df.sort_values(by="Score", ascending=False)

    return df