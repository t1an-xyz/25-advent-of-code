import sys

NUM_BATTERIES = 12


if __name__ == "__main__":
    # Let f(i,d) be the largest number that can be formed by taking d digits from the subarray a[i:n].
    # f(i,d) = max(a[i] * 10(d-1) + f(i+1,d-1), f(i+1,d))

    total = 0

    for line in sys.stdin:
        nums = [int(x) for x in line.strip()]
        memo = [0] * NUM_BATTERIES
        memo[0] = nums[-1]
        for i in range(len(nums) - 2, -1, -1):
            # using 1 battery is max of this and prev
            new_memo = [0] * NUM_BATTERIES
            new_memo[0] = max(memo[0], nums[i])
            for d in range(1, min(NUM_BATTERIES, len(nums) - i)):
                # using d+1 batteries in [i:n]
                new_memo[d] = max(memo[d], memo[d - 1] + nums[i] * 10**d)

            memo = new_memo

        total += memo[-1]

    print(total)
