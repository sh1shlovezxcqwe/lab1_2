def bubble_sort(arr, ascending=True):
    n = len(arr)
    for i in range(n - 1):
        for j in range(0, n - i - 1):
            if ascending:
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
            else:
                if arr[j] < arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def main():
    print("Программа для сортировки чисел методом пузырька")

    n = int(input("Введите количество чисел для сортировки: "))
    numbers = []

    for i in range(n):
        num = float(input(f"Введите число {i + 1}: "))
        numbers.append(num)

    direction = input("Введите направление сортировки (возрастание/убывание): ").lower()
    ascending = direction != "убывание"

    sorted_numbers = bubble_sort(numbers, ascending)

    direction_text = "по возрастанию" if ascending else "по убыванию"
    print(f"Отсортированный массив ({direction_text}):", sorted_numbers)


if __name__ == "__main__":
    main()