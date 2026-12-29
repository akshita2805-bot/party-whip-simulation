"""How does a party whip change what a parliament passes?

A toy model: the numbers are assumptions, not estimates of India's Parliament.
"""
import numpy as np

SEATS = np.array([55, 45])      # government, opposition
CENTRES = np.array([0.3, -0.3])  # average party position (-1 to 1)
SPREAD = 0.1                    # disagreement inside a party
PENALTY = 0.6                 # cost of defying the whip
VOTER_WEIGHT = 0.5               # voters' wishes vs own views
NOISE = 0.15                     # randomness in each vote
BILLS, RUNS = 200, 200


def run(scenario, seed):
    rng = np.random.default_rng(seed)
    party = np.repeat([0, 1], SEATS)
    own = rng.normal(CENTRES[party], SPREAD)
    voters = rng.normal(CENTRES[party], SPREAD)

    passed = defeats = mismatch = 0
    for _ in range(BILLS):
        bill = rng.normal(CENTRES[0], 0.3)   # proposed by government
        confidence = rng.random() < 0.1      # confidence or money bill
        status_quo = rng.uniform(-1, 1)

        # positive value = prefers the bill to the status quo
        def gain(ideal):
            return np.abs(ideal - status_quo) - np.abs(ideal - bill)

        utility = ((1 - VOTER_WEIGHT) * gain(own)
                   + VOTER_WEIGHT * gain(voters)
                   + rng.normal(0, NOISE, party.size))

        whipped = scenario == "strict" or (scenario == "confidence_only" and confidence)
        if whipped:
            # government whips yes; opposition follows its median member
            opp_line = 1 if np.median(gain(own[party == 1])) > 0 else -1
            line = np.where(party == 0, 1, opp_line)
            utility += PENALTY * line

        result = (utility > 0).sum() > party.size / 2
        wanted = (gain(voters) > 0).sum() > party.size / 2
        passed += result
        defeats += confidence and not result
        mismatch += result != wanted

    return passed / BILLS, defeats, mismatch / BILLS


for scenario in ["no_whip", "strict", "confidence_only"]:
    results = np.array([run(scenario, s) for s in range(RUNS)])
    p, d, m = results.mean(axis=0)
    print(f"{scenario:16} passed {p:.1%} | confidence defeats {d:.2f} | against voters {m:.1%}")
