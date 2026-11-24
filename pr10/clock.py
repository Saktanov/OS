
def clock(pages, capacity):
    frames = [None] * capacity
    bits = [0] * capacity
    hand = 0
    faults = 0

    for page in pages:
        if page in frames:
            index = frames.index(page)
            bits[index] = 1
            continue

        faults += 1

        while frames[hand] is not None and bits[hand] == 1:
            bits[hand] = 0
            hand = (hand + 1) % capacity

        frames[hand] = page
        bits[hand] = 1
        hand = (hand + 1) % capacity

    return faults
