"""
Page Replacement Algorithms: FIFO, LRU
Each function returns (steps, faults, total_faults)
  steps:        list of frame snapshots per page reference
  faults:       list of bool (True = page fault)
  total_faults: int
"""


def fifo(pages, num_frames):
    """First-In First-Out page replacement."""
    frames = [None] * num_frames
    pointer = 0
    loaded = set()
    steps = []
    faults = []

    for page in pages:
        if page in loaded:
            faults.append(False)
        else:
            faults.append(True)
            if frames[pointer] is not None:
                loaded.discard(frames[pointer])
            frames[pointer] = page
            loaded.add(page)
            pointer = (pointer + 1) % num_frames

        steps.append(frames[:])

    return steps, faults, sum(faults)


def lru(pages, num_frames):
    """Least Recently Used page replacement."""
    frames = [None] * num_frames   # fixed frame slots
    page_slot = {}                  # page -> slot index
    time_used = {}                  # page -> last access timestamp
    next_empty = 0                  # pointer to next empty slot (during fill-up phase)
    steps = []
    faults = []

    for t, page in enumerate(pages):
        if page in page_slot:
            # Hit – update recency
            faults.append(False)
            time_used[page] = t
        else:
            # Fault
            faults.append(True)
            if next_empty < num_frames:
                # Empty slot available
                slot = next_empty
                next_empty += 1
            else:
                # Evict LRU page (minimum time_used)
                lru_page = min(page_slot, key=lambda p: time_used[p])
                slot = page_slot[lru_page]
                del page_slot[lru_page]
                del time_used[lru_page]

            frames[slot] = page
            page_slot[page] = slot
            time_used[page] = t

        steps.append(frames[:])

    return steps, faults, sum(faults)
