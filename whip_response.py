"""How does a party whip change what a parliament passes?

A toy model: the numbers are assumptions, not estimates of India's Parliament.
"""
import numpy as np

SEATS = np.array([55, 45])      # government, opposition
CENTRES = np.array([0.3, -0.3])  # average party position (-1 to 1)
SPREAD = 0.3                     # disagreement inside a party
PENALTY = 0.6                    # cost of defying the whip
VOTER_WEIGHT = 0.5               # voters' wishes vs own views
NOISE = 0.15                     # randomness in each vote
BILLS, RUNS = 200, 200


def run(scenario, seed):
    rng = np.random.default_rng(seed)
    party = np.repeat([0, 1], SEATS)
    own = rng.normal(CENTRES[party], SPREAD)
    voters = rng.normal(CENTRES[party], SPREAD)

    passed = defeats = mismatch = softened = 0
    for _ in range(BILLS):
        bill = rng.normal(CENTRES[0], 0.3)   # proposed by government
        confidence = rng.random() < 0.1      # confidence or money bill
        status_quo = rng.uniform(-1, 1)

        whipped = scenario == "strict" or (scenario == "confidence_only" and confidence)
        noise = rng.normal(0, NOISE, party.size)

        # positive value = prefers the bill to the status quo
        def gain(ideal, bill):
            return np.abs(ideal - status_quo) - np.abs(ideal - bill)

        def support(bill):
            utility = ((1 - VOTER_WEIGHT) * gain(own, bill)
                       + VOTER_WEIGHT * gain(voters, bill))
            if whipped:
                # government whips yes; opposition follows its median member
                opp_line = 1 if np.median(gain(own[party == 1], bill)) > 0 else -1
                utility = utility + PENALTY * np.where(party == 0, 1, opp_line)
            return utility

        # the government moves the bill towards the status quo until it
        # expects a majority (it cannot foresee the random noise)
        for step in np.linspace(0, 0.9, 10):
            offer = bill + step * (status_quo - bill)
            if (support(offer) > 0).sum() > party.size / 2:
                softened += step > 0
                bill = offer
                break
        utility = support(bill) + noise

        result = (utility > 0).sum() > party.size / 2
        wanted = (gain(voters, bill) > 0).sum() > party.size / 2
        passed += result
        defeats += confidence and not result
        mismatch += result != wanted

    return passed / BILLS, defeats, mismatch / BILLS, softened / BILLS


for scenario in ["no_whip", "strict", "confidence_only"]:
    results = np.array([run(scenario, s) for s in range(RUNS)])
    p, d, m, c = results.mean(axis=0)
    print(f"{scenario:16} passed {p:.1%} | confidence defeats {d:.2f} | against voters {m:.1%} | softened {c:.1%}")
