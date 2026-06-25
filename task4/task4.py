def read_numbers_from_file(filename):
    with open(filename) as file:
        numbers = []
        for line in file:
            line = line.strip()
            if line:
                numbers.append(int(line))
        return numbers


def min_moves_to_equal(nums):
    if not nums:
        return 0
    sorted_nums = sorted(nums)
    n = len(sorted_nums)
    target = sorted_nums[n // 2]
    total_moves = sum(abs(num - target) for num in nums)

    return total_moves


def main():
    filename = input()
    nums = read_numbers_from_file(filename)
    moves = min_moves_to_equal(nums)
    MAX_MOVES = 20
    if moves <= MAX_MOVES:
        print(moves)
    else:
        print(
            "20 ходов недостаточно для приведения всех элементов массива к одному числу"
        )


if __name__ == "__main__":
    main()
