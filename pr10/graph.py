import matplotlib.pyplot as plt
import matplotlib.pyplot as plt

from replace import fifo, lru, optimal
from clock import clock

pages = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]

algorithms = {
    "FIFO": fifo,
    "LRU": lru,
    "Optimal": optimal,
    "Clock": clock
}

for name, algorithm in algorithms.items():
    results = [
        algorithm(pages, frames)
        for frames in range(1, 9)
    ]

    plt.plot(range(1, 9), results, marker="o", label=name)

plt.xlabel("Количество кадров")
plt.ylabel("Количество страничных отказов")
plt.title("Сравнение алгоритмов замещения страниц")
plt.xticks(range(1, 9))
plt.legend()
plt.grid()
plt.savefig("page_faults.png")
plt.close()
