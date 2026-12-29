# Party whips and voter representation: a toy model

## Question
India's anti-defection law can disqualify legislators who vote against their party's whip.
In a simple model, how does a whip affect government defeats and agreement with voters?

## Method
- 100 simulated legislators: 55 government, 45 opposition.
- Each legislator weighs their own view and their voters' view. A whip adds a penalty for defying the party.
- 200 bills per run, 200 runs. About 10% are confidence or money bills.
- Three scenarios: no whip, whip on every vote, whip only on confidence and money bills.

## Results (penalty 0.6, spread 0.3)

| Scenario | Bills passed | Confidence defeats per run | Against voter majority |
|---|---|---|---|
| No whip | 67.9% | 6.21 | 6.0% |
| Whip on every vote | 97.3% | 0.48 | 29.6% |
| Whip on confidence/money bills | 70.7% | 0.48 | 8.3% |

![Effect of whip strength](whip_results.png)

The limited whip had far less voter mismatch than the full whip. This held for penalties
0.2 to 1.0 (at spread 0.3) and spreads 0.1 to 0.5 (at penalty 0.6).

## Extension: government response
The government moves a bill towards the existing policy when it expects to lose.

| Scenario | Bills passed | Confidence defeats per run | Against voter majority | Bills softened |
|---|---|---|---|---|
| No whip | 75.2% | 4.85 | 7.7% | 13.2% |
| Whip on every vote | 98.1% | 0.34 | 30.4% | 1.8% |
| Whip on confidence/money bills | 77.4% | 0.34 | 9.9% | 12.1% |

Under the limited whip the government compromises much more often than under the full whip.

## Limitations
- Parameters are assumed, not estimated from real data.
- Governments do not fall after a defeat.
- Equal defeats under both whips follow from how the model is built.
- In the extension, the government knows every legislator's and voter position exactly.

## How to run
    pip install numpy matplotlib
    python whip_sim.py       # main model
    python plot.py           # graph (values typed in from earlier runs)
    python whip_response.py  # government response
