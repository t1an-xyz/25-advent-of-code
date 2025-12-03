import sys


if __name__ == "__main__":
    total_jolts = 0

    for line in sys.stdin:
        nums = [int(x) for x in line.strip()]

        largest_digit_after = nums[-1]
        best_so_far = 0
        for i in range(len(nums) - 2, -1, -1):
            best_so_far = max(best_so_far, nums[i] * 10 + largest_digit_after)
            largest_digit_after = max(largest_digit_after, nums[i])

        total_jolts += best_so_far

    print(total_jolts)
