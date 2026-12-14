# Blackjack AI (Reinforcement Learning)

A small Python project that learns when to **hit** or **stand** in Blackjack using a Q-table and trial-and-error. The agent plays simulated hands, receives a reward for the outcome, and gradually improves its action values.

## What it does

The project includes a Blackjack game, a tabular reinforcement-learning agent, a training script, an interactive play script, and a small script for inspecting learned values.

The agent's state is:

```text
(player total, dealer's visible card, usable ace)
```

Its actions are `0 = stand` and `1 = hit`. The game awards `+1` for a win, `0` for a tie, and `-1` for a loss.

## How to run

Use Python 3. From the project directory:

```bash
python train.py
python play.py
```

Training runs 50,000 hands and writes the learned Q-table to `brain.pkl`. Run `play.py` after training; it loads that file and plays one hand using the learned policy.

To inspect the learned values for the example state in `test.py`, run:

```bash
python test.py
```

`test.py` expects `brain.pkl` to exist. The project currently uses Python's standard library, so no third-party packages are required.

## How it learns

At each decision, the agent observes the state and chooses an action. During training it uses an **epsilon-greedy** policy:

- With probability `epsilon`, it explores by choosing a random action.
- Otherwise, it chooses the action with the higher stored Q-value.

Training starts with `epsilon = 1` and multiplies it by `0.9999` after each hand, so the agent gradually shifts from exploration toward using what it has learned. The Q-table begins with zero values.

After a hand, the outcome reward updates the values for the state/action decisions in that hand. The learning rate is `alpha = 0.01`: it controls how much each new update changes an existing estimate. In `play.py`, the policy is called with `epsilon = 0`, so it uses the learned values without random exploration.

## The ace problem

An ace can count as either 1 or 11. In `game.py`, `add_card` treats a newly drawn ace as 11 when that keeps the hand at 21 or below; otherwise it counts as 1. The `usable_ace` flag records whether an ace is currently being counted as 11.

If a hand goes over 21 while it has a usable ace, the game subtracts 10 and changes that ace to count as 1. This avoids treating a flexible ace as an automatic bust.

## From averages to alpha

One observed Q-value moved from about **-0.066 to -0.051**. A Q-value is the agent's estimate for an action in a particular state; it is not a win percentage.

The learning rate explains why new experience can move that estimate. With a small `alpha` of `0.01`, each update nudges the existing value toward a better estimate instead of replacing it with the latest hand's reward. A sequence of small updates can therefore move a value gradually as the agent encounters more hands.

## Results

The repository's `test.py` loads `brain.pkl` and prints the learned hit and stand values for one example state: player total 17, dealer card 7, and no usable ace. It does not currently run a multi-hand win-rate benchmark.

| Opponent | Result in this repository |
| --- | --- |
| Random policy | Not measured yet |
| Stand on 17 | Not measured yet |
| Basic strategy | Not measured yet |

These comparisons need a separate evaluation loop over many hands. Until those runs are recorded, the Q-values from `test.py` should not be presented as head-to-head results.

## What I learned the hard way

- **The ±2 trick 😏:** Small offsets around score boundaries can send an experience to a different state bucket. Keep the state used for action selection consistent with the state used when learning, and check boundary cases carefully.
- **Rare states:** Some combinations of player total, dealer card, and usable ace occur much less often than others. A compact Q-table does not guarantee every state/action pair gets enough experience.
- **Epsilon on match day:** Exploration helps the agent learn, but random actions can make evaluation noisy. The interactive script uses `epsilon = 0` so the trained policy plays greedily.

## Project files

- `game.py` — cards, ace handling, dealer behavior, and hand rewards.
- `agent.py` — Q-table, epsilon-greedy action choice, and learning.
- `train.py` — trains for 50,000 hands and saves `brain.pkl`.
- `play.py` — loads the saved Q-table and plays a hand.
- `test.py` — prints hit/stand Q-values for one example state.

---

A learning project about turning game outcomes into better decisions, one hand at a time.
