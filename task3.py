def print_state(pegs: dict[str, list[int]]) -> None:
    print(f"Поточний стан: {{'A': {pegs['A']}, 'B': {pegs['B']}, 'C': {pegs['C']}}}")


def move_disk(pegs: dict[str, list[int]], src: str, dst: str) -> None:
    disk = pegs[src].pop()
    pegs[dst].append(disk)
    print(f"Перемістити диск {disk} з {src} на {dst}")
    print_state(pegs)


def hanoi(n: int, src: str, dst: str, aux: str, pegs: dict[str, list[int]]) -> None:
    if n == 0:
        return
    hanoi(n - 1, src, aux, dst, pegs)
    move_disk(pegs, src, dst)
    hanoi(n - 1, aux, dst, src, pegs)


def main():
    try:
        n = int(input("Введіть кількість дисків n: "))
    except ValueError:
        print("Потрібно ввести ціле число.")
        return

    if n <= 0:
        print("n має бути додатнім.")
        return

    pegs = {
        "A": list(range(n, 0, -1)),
        "B": [],
        "C": [],
    }

    print("Початковий стан:")
    print_state(pegs)
    hanoi(n, "A", "C", "B", pegs)
    print("Кінцевий стан:")
    print_state(pegs)


if __name__ == "__main__":
    main()
