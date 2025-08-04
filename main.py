# Standard Kadane's algorithm to find maximum subarray sum
def kadane(a):
    n = len(a)
    max_so_far = 0
    max_ending_here = 0

    for i in range(0, n):
        max_ending_here += a[i]

        if max_ending_here < 0:
            max_ending_here = 0

        if max_so_far < max_ending_here:
            max_so_far = max_ending_here

    return max_so_far

# Function to return the maximum circular contiguous sum in a[]
def maxCircularSum(a):
    n = len(a)

    # Step 1: Standard Kadane's algorithm
    max_kadane = kadane(a)

    # Step 2: Total sum and invert elements
    max_wrap = 0
    for i in range(0, n):
        max_wrap += a[i]
        a[i] = -a[i]

    # Step 3: Add inverted Kadane result
    max_wrap += kadane(a)

    # Step 4: Return the maximum of the two cases
    return max(max_kadane, max_wrap)

# Test array
a = [11, 10, -20, 5, -3, -5, 8, -13, 10]
print("Maximum circular sum is", maxCircularSum(a))

