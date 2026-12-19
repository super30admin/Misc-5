'''
1004 Max Consecutive Ones III
https://leetcode.com/problems/max-consecutive-ones-iii/description/

Given a binary array nums and an integer k, return the maximum number of consecutive 1's in the array if you can flip at most k 0's.

Example 1:
Input: nums = [1,1,1,0,0,0,1,1,1,1,0], k = 2
Output: 6
Explanation: [1,1,1,0,0,1,1,1,1,1,1]
Bolded numbers were flipped from 0 to 1. The longest subarray is underlined.

Example 2:
Input: nums = [0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1], k = 3
Output: 10
Explanation: [0,0,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1]
Bolded numbers were flipped from 0 to 1. The longest subarray is underlined.

Constraints:
1 <= nums.length <= 10^5
nums[i] is either 0 or 1.
0 <= k <= nums.length

Solution:
1. Brute Force
We start from every index and build all subarrays ending at any point after that. While building the subarray, we count how many zeros are included.
If we are within k zero flips, we update the max length found.
https://youtu.be/4Ul2DCALeOs?t=222
Time: O(N^2), Space: O(1)

2. Sliding Window 1
We go through the array and if it is 0, we flip it to a 1 and reduce k by 1 (if nums[i] == 0: k--). If we cross the limit of k (i.e., k < 0), we move the left pointer forward to drop a flipped zero (if k < 0 and nums[left] == 0: k++).
We keep track of the maximum window size where we can keep at most k zero flips.
https://youtu.be/dwbmt9g38lI?t=1937 (JS)
Time: O(2N), Space: O(1)

3. Sliding Window 2
This is similar to the previous sliding window solution but with one change
which makes it work in O(N) time instead of O(2N). Slightly trickier to understand since we don't move the left pointer all the way to the left most 0. Instead, we just move it by 1 step. This helps to get rid of the inner while loop.
https://youtu.be/dwbmt9g38lI?t=2374 (JS)
https://youtu.be/4Ul2DCALeOs?t=1076 (RK)
Time: O(N), Space: O(1)
'''
from typing import List

def longestOnes_bruteForce(nums: List[int], k: int) -> int:
    ''' Time: O(N^2), Space: O(1) '''
    if not nums:
        return 0
    N = len(nums)
    max_len = 0
    for i in range(N): # left pointer
        max_flips = k
        for j in range(i, N): # right pointer
            if nums[j] == 0:
                max_flips -= 1
            if max_flips < 0: # excess zeros
                break
            max_len = max(max_len, j - i + 1)
    return max_len

# Siliding Window 1 solution but verbose
# def longestOnes_slidingWindow1(nums: List[int], k: int) -> int:
#     ''' Time: O(2N), Space: O(1) '''
#     if not nums:
#         return 0
#     N = len(nums)
#     left, i = 0,0
#     max_len = 0
#     zc = 0
#     while i < N:

#         # Expand i until we hit the (k+1)-th zero or end of array
#         while i < N:
#             if nums[i] == 0:
#                 if zc == k: # Stop BEFORE adding the extra zero
#                     break
#                 zc += 1
#             i += 1

#         # At current index i, we have the (k+1)th zero
#         zc += 1

#         # sub-array = [left, ..., i-1]
#         max_len = max(max_len, (i-1) - left + 1)

#         # If we hit the end of the array, we are done
#         if i == N:
#             break

#         # Forgo the earliest 0 in the sub-array and place
#         # the left pointer just after the earliest 0
#         while zc != k:
#             if nums[left] == 0:
#                 zc -= 1 # lose the 0
#             left += 1

#         i += 1

#     return max_len

def longestOnes_slidingWindow1(nums: List[int], k: int) -> int:
    ''' Time: O(2N), Space: O(1) '''
    N = len(nums)
    left = 0
    max_len = 0

    for i in range(N): # O(N)
        if nums[i] == 0:
            k -= 1 # decrement k to indicate adding a 0

        if k < 0:
            # i points to an extra incoming 0
            # i.e., num zeros in window ([left, ..., i]) = k + 1

            # move left pointer to get rid of the left most 0
            while left < N and nums[left] != 0: # O(N)
                left += 1

            # At this point, nums[left] is a 0 (left most 0)
            left += 1 # forgo the left most 0

            k += 1 # increment k to indicate losing a 0

        # window = [left, ...., i]
        max_len = max(max_len, i - left + 1)

    return max_len

def longestOnes_slidingWindow2(nums: List[int], k: int) -> int:
    ''' Time: O(N), Space: O(1) '''
    N = len(nums)
    left = 0
    max_len = 0

    for i in range(N): # O(N)
        if nums[i] == 0:
            k -= 1 # decrement k to indicate adding a 0

        if k < 0: # window contains excess 0s
            # i points to an extra incoming 0
            # i.e., num zeros in window ([left, ..., i]) = k + 1

            # Move left only by 1 step.
            # If nums[left] == 0, we get rid of it and indicate this by
            # incrementing k.
            # Else, we don't touch k
            if nums[left] == 0:
                k += 1
            left += 1

        if k >= 0:
            # why not k==0? because num zeros in the entire nums array may be
            # <= k
            # window = [left, ...., i]
            max_len = max(max_len, i - left + 1)

    return max_len


def run_tests():
    tests = [([1,1,1,0,0,0,1,1,1,1,0], 2, 6),
             ( [0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1], 3, 10),
             ( [0,0,0,1], 4, 4), # case where num zeros = 3 < k = 4
    ]
    for test in tests:
        nums, k, ans = test[0], test[1], test[2]
        print(f"\narray = {nums}")
        print(f"k = {k}")
        for method in ['brute-force', 'sliding-window-1', 'sliding-window-2']:
            if method == 'brute-force':
                max_len = longestOnes_bruteForce(nums, k)
            elif method == 'sliding-window-1':
                max_len = longestOnes_slidingWindow1(nums, k)
            elif method == 'sliding-window-2':
                max_len = longestOnes_slidingWindow2(nums, k)
            print(f"Method {method}: Max no. of consecutive 1's + {k} flips = {max_len}")
            passed = (ans == max_len)
            assert passed == True, f"Test case failed, expected = {ans}"
            print(f"Pass: {passed}")
    print(f"\nDONE")

run_tests()