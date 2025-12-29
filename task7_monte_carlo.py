import random
from collections import defaultdict
import matplotlib.pyplot as plt

def monte_carlo_dice_simulation(rolls=1_000_000):
    results = defaultdict(int)

    for _ in range(rolls):
        dice_sum = random.randint(1, 6) + random.randint(1, 6)
        results[dice_sum] += 1

    probabilities = {s: results[s] / rolls for s in range(2, 13)}
    return probabilities

def analytical_probabilities():
    return {
        2: 1/36,
        3: 2/36,
        4: 3/36,
        5: 4/36,
        6: 5/36,
        7: 6/36,
        8: 5/36,
        9: 4/36,
        10: 3/36,
        11: 2/36,
        12: 1/36
    }

def print_table(mc, analytical):
    print(f"{'Sum':>3} | {'Monte Carlo':>12} | {'Analytical':>12}")
    print("-" * 36)
    for s in range(2, 13):
        print(f"{s:>3} | {mc[s]:>12.5f} | {analytical[s]:>12.5f}")

def plot_results(mc, analytical):
    sums = list(range(2, 13))
    mc_values = [mc[s] for s in sums]
    an_values = [analytical[s] for s in sums]

    plt.figure(figsize=(10, 6))
    plt.bar(sums, mc_values, width=0.4, label="Monte Carlo", align="center")
    plt.plot(sums, an_values, color="red", marker="o", label="Analytical")
    plt.xlabel("Sum of dice")
    plt.ylabel("Probability")
    plt.title("Monte Carlo vs Analytical Probabilities")
    plt.legend()
    plt.grid(axis="y")
    plt.show()

if __name__ == "__main__":
    mc_probs = monte_carlo_dice_simulation()
    an_probs = analytical_probabilities()
    print_table(mc_probs, an_probs)
    plot_results(mc_probs, an_probs)
