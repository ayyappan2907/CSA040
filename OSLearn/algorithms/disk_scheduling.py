"""
Disk Scheduling Algorithms: FCFS, SSTF, SCAN (LOOK variant)
Each function returns (sequence, total_seek)
  sequence:    list of head positions visited (starting from initial head)
  total_seek:  total seek distance (int)
"""


def fcfs_disk(requests, head):
    """Serve requests in the order they arrive."""
    sequence = [head] + list(requests)
    total = sum(abs(sequence[i + 1] - sequence[i]) for i in range(len(sequence) - 1))
    return sequence, total


def sstf(requests, head):
    """Shortest Seek Time First – always service the nearest pending request."""
    remaining = list(requests)
    sequence = [head]
    current = head

    while remaining:
        closest = min(remaining, key=lambda x: abs(x - current))
        sequence.append(closest)
        current = closest
        remaining.remove(closest)

    total = sum(abs(sequence[i + 1] - sequence[i]) for i in range(len(sequence) - 1))
    return sequence, total


def scan(requests, head, direction="right"):
    """
    SCAN (LOOK variant) – move in one direction servicing requests,
    then reverse and service remaining requests.
    direction: 'right' (toward higher cylinders) or 'left' (toward lower).
    """
    remaining = sorted(requests)
    sequence = [head]

    if direction == "right":
        right = [r for r in remaining if r >= head]
        left = sorted([r for r in remaining if r < head], reverse=True)
        for r in right:
            sequence.append(r)
        for r in left:
            sequence.append(r)
    else:  # left
        left = sorted([r for r in remaining if r <= head], reverse=True)
        right = [r for r in remaining if r > head]
        for r in left:
            sequence.append(r)
        for r in right:
            sequence.append(r)

    total = sum(abs(sequence[i + 1] - sequence[i]) for i in range(len(sequence) - 1))
    return sequence, total
