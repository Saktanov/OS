
def fifo(pages, capacity):
    frames = []
    queue = []
    faults = 0

    for page in pages:
        if page not in frames:
            faults += 1

            if len(frames) < capacity:
                frames.append(page)
            else:
                old = queue.pop(0)
                frames.remove(old)
                frames.append(page)

        if page not in queue:
            queue.append(page)

    return faults


def lru(pages, capacity):
    frames = []
    last_used = {}
    faults = 0

    for time, page in enumerate(pages):
        if page not in frames:
            faults += 1

            if len(frames) >= capacity:
                old = min(frames, key=lambda p: last_used[p])
                frames.remove(old)

            frames.append(page)

        last_used[page] = time

    return faults


def optimal(pages, capacity):
    frames = []
    faults = 0

    for i, page in enumerate(pages):
        if page not in frames:
            faults += 1

            if len(frames) >= capacity:
                future = pages[i + 1:]

                distances = []
                for p in frames:
                    if p in future:
                        distances.append(future.index(p))
                    else:
                        distances.append(float("inf"))

                victim = frames[distances.index(max(distances))]
                frames.remove(victim)

            frames.append(page)

    return faults


def main():
    pages = list(map(int, input(
        "Введите строку страниц через пробел: "
    ).split()))

    for frames in [3, 4]:
        print(f"\nКоличество кадров: {frames}")
        print("FIFO:", fifo(pages, frames))
        print("LRU:", lru(pages, frames))
        print("Optimal:", optimal(pages, frames))


if __name__ == "__main__":
    main()
