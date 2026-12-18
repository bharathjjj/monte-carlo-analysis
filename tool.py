import argparse
import json
import math
import random
import statistics

def quantile(sorted_values, fraction):
    position = (len(sorted_values) - 1) * fraction
    lower = math.floor(position)
    upper = math.ceil(position)
    weight = position - lower
    return sorted_values[lower] * (1 - weight) + sorted_values[upper] * weight

def simulate(samples, seed, resistance, capacitance, tolerance, lower, upper):
    if not 1 <= samples <= 1_000_000:
        raise ValueError("samples must be between 1 and 1000000")
    if not all(math.isfinite(x) for x in (resistance, capacitance, tolerance, lower, upper)):
        raise ValueError("Parameters must be finite")
    if resistance <= 0 or capacitance <= 0 or not 0 <= tolerance < 1 or not 0 < lower <= upper:
        raise ValueError("Invalid component parameters or yield bounds")
    rng = random.Random(seed)
    values = []
    for _ in range(samples):
        r = resistance * (1 + rng.uniform(-tolerance, tolerance))
        c = capacitance * (1 + rng.uniform(-tolerance, tolerance))
        product = 2 * math.pi * r * c
        if product <= 0 or not math.isfinite(product):
            raise ValueError("Component values exceed numerical range")
        values.append(1 / product)
    values.sort()
    return dict(samples=samples, seed=seed, mean_hz=statistics.mean(values),
                p05_hz=quantile(values, 0.05), p50_hz=quantile(values, 0.5),
                p95_hz=quantile(values, 0.95),
                yield_fraction=sum(lower <= x <= upper for x in values) / samples)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples", type=int, default=10000)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--resistance", type=float, default=1000)
    parser.add_argument("--capacitance", type=float, default=1e-9)
    parser.add_argument("--tolerance", type=float, default=0.05)
    parser.add_argument("--lower", type=float, default=140000)
    parser.add_argument("--upper", type=float, default=180000)
    args = parser.parse_args()
    print(json.dumps(simulate(args.samples, args.seed, args.resistance, args.capacitance,
                              args.tolerance, args.lower, args.upper), indent=2))

if __name__ == "__main__":
    main()
