import matplotlib.pyplot as plt

penalty = [0.2, 0.4, 0.6, 0.8, 1.0]
strict = [12.1, 23.6, 29.6, 31.7, 32.2]
confidence_only = [6.6, 7.7, 8.3, 8.4, 8.5]

plt.plot(penalty, strict, marker="o", label="Whip on every vote")
plt.plot(penalty, confidence_only, marker="o", label="Whip on confidence/money bills")
plt.xlabel("Penalty for defying the whip")
plt.ylabel("Outcomes against voter majority (%)")
plt.title("Effect of whip strength (toy model)")
plt.legend()
plt.savefig("whip_results.png", dpi=200)
plt.show()