from itertools import combinations
from pathlib import Path
from collections import Counter
import pandas as pd
import argparse

BASE = Path(__file__).resolve().parent
OUTPUTS = BASE / 'outputs'
OUTPUTS.mkdir(exist_ok=True)

MIN_SUPPORT = 0.08
MIN_CONFIDENCE = 0.65


def transaction_from_row(row):
    return {
        f"road_type={row['road_type']}",
        f"weather={row['weather']}",
        f"cause={row['cause']}",
        f"light_condition={row['light_condition']}",
        f"vehicle_type={row['vehicle_type']}",
        f"risk_label={row['risk_label']}"
    }


def main():
    parser = argparse.ArgumentParser(description='Apriori rule mining for accident data')
    parser.add_argument('--data', type=str, required=True, help='Path to CSV data file')
    parser.add_argument('--min_support', type=float, default=MIN_SUPPORT, help='Minimum support threshold')
    parser.add_argument('--min_confidence', type=float, default=MIN_CONFIDENCE, help='Minimum confidence threshold')
    
    args = parser.parse_args()
    
    df = pd.read_csv(args.data)
    transactions = [transaction_from_row(row) for _, row in df.iterrows()]
    n = len(transactions)

    item_counts = Counter()
    pair_counts = Counter()

    for trans in transactions:
        for item in trans:
            item_counts[frozenset([item])] += 1
        for combo in combinations(sorted(trans), 2):
            pair_counts[frozenset(combo)] += 1

    rules = []
    for pair, count in pair_counts.items():
        support = count / n
        if support < args.min_support:
            continue
        a, b = list(pair)
        conf_ab = count / item_counts[frozenset([a])]
        conf_ba = count / item_counts[frozenset([b])]
        if conf_ab >= args.min_confidence:
            rules.append((a, b, support, conf_ab))
        if conf_ba >= args.min_confidence:
            rules.append((b, a, support, conf_ba))

    rules_df = pd.DataFrame(rules, columns=['antecedent','consequent','support','confidence'])
    rules_df = rules_df.sort_values(['confidence','support'], ascending=False).drop_duplicates().reset_index(drop=True)
    rules_df.to_csv(OUTPUTS / 'association_rules.csv', index=False)

    # risk-focused rules
    risk_rules = rules_df[rules_df['consequent'].str.startswith('risk_label=')].copy()
    risk_rules.head(15).to_csv(OUTPUTS / 'top_risk_rules.csv', index=False)

    print('Apriori-style rule mining completed.')
    print(OUTPUTS / 'association_rules.csv')
    print(OUTPUTS / 'top_risk_rules.csv')
    if not risk_rules.empty:
        print('\nTop risk-related rules:')
        print(risk_rules.head(10).to_string(index=False))


if __name__ == '__main__':
    main()
