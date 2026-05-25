import sys

lines = sys.stdin.read().splitlines()

n = int(lines[0])
electors = {}
for i in range(1, n + 1):
    state, count = lines[i].rsplit(" ", 1)
    electors[state] = int(count)

state_votes = {}
for line in lines[n + 1:]:
    if not line.strip():
        continue
    state, candidate = line.split()
    if state not in state_votes:
        state_votes[state] = {}
    state_votes[state][candidate] = state_votes[state].get(candidate, 0) + 1

all_candidates = set()
for sv in state_votes.values():
    all_candidates.update(sv.keys())

candidate_electors = {c: 0 for c in all_candidates}

for state, votes in state_votes.items():
    max_v = max(votes.values())
    winners = sorted(c for c, v in votes.items() if v == max_v)
    winner = winners[0]
    candidate_electors[winner] += electors[state]

items = sorted(candidate_electors.items(), key=lambda x: (-x[1], x[0]))
for name, count in items:
    print(name, count)
