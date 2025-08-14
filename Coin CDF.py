import scipy.stats as stats

# Calculate the Probability
Probability = 1 -stats.binom.cdf(6, 10, 0.5)

print("The Probability Of Getting more than 6 Heads in 10 Coin Flips Is -", Probability)