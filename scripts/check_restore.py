"""Solve the two-site physical transition chain over the rationals.

Site 0 is the restoration target. A negative count denotes a sleeper.
Include all repeated visits and ineffective sleeps, with no time cutoff.
"""
from itertools import product
from math import comb
from sympy import Matrix, Rational as Q, eye, zeros

SLEEP = (Q(2, 5), Q(1, 3))
# Each row lists probabilities to target, second site and sink.
JUMP = ((Q(1, 4), Q(1, 2), Q(1, 4)), (Q(1, 3), Q(1, 6), Q(1, 2)))
LIMIT = 4
STATES = sorted((a, b) for a, b in product(range(-1, LIMIT + 1), repeat=2)
                if abs(a) + abs(b) <= LIMIT)
INDEX = {state: i for i, state in enumerate(STATES)}
SINKS = [state for state in STATES if max(state) <= 0]
UPSETS = [Matrix(bits) for bits in product((0, 1), repeat=4)
          if all(bits[i] <= bits[j] for i, s in enumerate(SINKS)
                 for j, t in enumerate(SINKS) if all(x >= y for x, y in zip(s, t)))]


def solve(theta):
    size = len(STATES)
    ordinary, success, kill = [zeros(size) for _ in range(3)]
    terminal = zeros(size, len(SINKS))
    for idx, state in enumerate(STATES):
        if state in SINKS:
            terminal[idx, SINKS.index(state)] = 1
            continue
        i = 1 if state[1] > 0 else 0
        sleeping = list(state)
        if state[i] == 1:
            sleeping[i] = -1
        ordinary[idx, INDEX[tuple(sleeping)]] += SLEEP[i]
        after = list(state)
        after[i] -= 1
        for j, prob in enumerate(JUMP[i]):
            destination = after.copy()
            if j < 2:
                destination[j] = abs(destination[j]) + 1
            p = (1 - SLEEP[i]) * prob
            if j == 0:
                success[idx, INDEX[tuple(destination)]] += p
                kill[idx, INDEX[tuple(after)]] += p
            else:
                ordinary[idx, INDEX[tuple(destination)]] += p
    full = (eye(size) - ordinary - theta * success - (1 - theta) * kill).inv()
    law = full * terminal
    derivative = full * (success - kill) * law
    no_kill = (eye(size) - ordinary - theta * success).inv()
    coefficients = [no_kill * terminal]
    for _ in range(LIMIT):
        coefficients.append((1 - theta) * no_kill * kill * coefficients[-1])
    assert sum(coefficients, zeros(size, 4)) == law
    addition = Matrix.vstack(*(law[INDEX[abs(a) + 1, b], :] for a, b in SINKS))
    return law, derivative, coefficients, addition - eye(4)


def check(theta):
    law, derivative, coefficients, change = solve(theta)
    cases = weighted = 0
    for incoming, tested, untested in product(range(LIMIT + 1), repeat=3):
        if incoming + tested + untested > LIMIT:
            continue
        dl = zeros(1, 4)
        joint = [zeros(1, 4) for _ in range(LIMIT + 1)]
        for r in range(tested + 1):
            p = comb(tested, r) * theta ** (tested - r) * (1 - theta) ** r
            dp = p * ((tested - r) / theta - r / (1 - theta))
            row = INDEX[untested + tested - r, incoming]
            dl += dp * law[row, :] + p * derivative[row, :]
            for m in range(LIMIT + 1 - r):
                joint[r + m] += p * coefficients[m][row, :]
        assert sum((m * v for m, v in enumerate(joint)), zeros(1, 4)) * change == (1 - theta) * dl
        cases += 1
        for threshold in range(LIMIT + 1):
            increment = sum(joint[threshold:], zeros(1, 4)) * change
            assert all((increment * test)[0] >= 0 for test in UPSETS)
            weighted += 1
    return cases, weighted * len(UPSETS)


if __name__ == "__main__":
    counts = [check(theta) for theta in (Q(1, 5), Q(1, 2), Q(4, 5))]
    print(len(STATES), "states,", len(UPSETS), "upsets")
    print(sum(x for x, _ in counts), "derivatives,", sum(y for _, y in counts), "weighted comparisons")
