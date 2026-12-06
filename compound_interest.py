"""A simple graph for Bernoulli banking example"""

import math
import matplotlib.pyplot as plt

def calculate_finances(start_credit: float,
                       yearly_interest: float,
                       total_period: float,
                       interest_accrual_period: list[int]) -> None:
    p = start_credit
    r = yearly_interest
    t = total_period

    # One amount per value of n: A = P * (1 + r/n) ** (n*t)
    amounts = [p * (1 + r / n) ** (n * t) for n in interest_accrual_period]

    # Continuous compounding with Euler's number: A = p * exp(r*t)
    amount_e = p * math.exp(r * t)

    fig, ax = plt.subplots(figsize=(8, 6)) # fig - the window, ax - the plotting area
    ax.plot(interest_accrual_period, amounts, marker='o',
            label='Compounded n times a year')
    ax.axhline(amount_e, linestyle='--', color='r',
               label=f'Compounding limit: {amount_e:.3f}$')
    ax.set_xscale('log') # Since the n values will grow by huge factors
    ax.margins(y=0.1)
    ax.set_xlabel('n - accrual periods per year, log scale')
    ax.set_ylabel(f'A - amount to pay after {t} years, $')
    ax.set_title(f'Start credit {p}$, yearly interest {r*100}%, total period {t} years')

    for i, (n, a) in enumerate(zip(interest_accrual_period, amounts)):
        # Puts the text next to a particular point
        ax.annotate(f'{a:.3f}', (n, a), textcoords='offset points',
                    xytext=(0, -16 if i % 2 else 8), ha='center') # For odd i the text goes below the point

    ax.legend(loc='lower right')

    fig.savefig('compound_interest.png')
    plt.show()

def main() -> None:
    calculate_finances(100, 0.20, 2,
                   [1, 2, 4, 12, 365, 8760, 525600])
    # The interest is added: yearly, twice a year, quarterly,
    # monthly, daily, hourly, every minute.


if __name__ == '__main__':
    main()