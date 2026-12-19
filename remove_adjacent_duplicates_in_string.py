'''
1209. Remove All Adjacent Duplicates in String II
https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string-ii/description/

You are given a string s and an integer k, a k duplicate removal consists of choosing k adjacent and equal letters from s and removing them, causing the left and the right side of the deleted substring to concatenate together.

We repeatedly make k duplicate removals on s until we no longer can.

Return the final string after all such duplicate removals have been made. It is guaranteed that the answer is unique.

Example 1:
Input: s = "abcd", k = 2
Output: "abcd"
Explanation: There's nothing to delete.

Example 2:
Input: s = "deeedbbcccbdaa", k = 3
Output: "aa"
Explanation:
First delete "eee" and "ccc", get "ddbbbdaa"
Then delete "bbb", get "dddaa"
Finally delete "ddd", get "aa"

Example 3:
Input: s = "pbbcggttciiippooaais", k = 2
Output: "ps"


Constraints:
1 <= s.length <= 10^5
2 <= k <= 10^4
s only contains lowercase English letters.

Solution:
1. Stack with Run-Length Encoding

Instead of repeatedly scanning the string after every deletion, use a stack to track consecutive character frequencies in a single pass. Store (character, consecutive_count) tuples on the stack. If a character repeats k times consecutively, we remove them from the stack. We build the result string by unwinding the remaining characters in the stack.

Algorithm:
 -- Iterate through each character c in s. Let c be the incoming character.
 -- If c == stack[-1][0] (c matches the character at the top of the stack):
    -- Replace the top tuple with an incremented count.
    -- If the count reaches k, pop the tuple from the stack
 -- If c != stack[-1][0], push (c, 1) onto the stack.

 -- Once we have processed all the characters in s, we will have the non-duplicate characters in the stack. Build the final string by multiplying each remaining character in the stack by its count and joining them.

Time: O(N), Space: O(N), N = no. of characters in the string s

https://youtu.be/4Ul2DCALeOs?t=2171

'''

def removeDuplicates(s: str, k: int) -> str:
    '''
       Time: O(N), Space: O(N), N = no. of characters in the string s
    '''
    stack = []
    N = len(s)
    for i in range(N):
        c = s[i]
        if stack and stack[-1][0] == c:
            stack[-1] = (c, stack[-1][1] + 1)
            if stack[-1][1] == k:
                stack.pop()
        else:
            stack.append((c, 1))

    return "".join([item[0]*item[1] for item in stack]) if stack else ""

def run_tests():
    tests = [
        ("abcd", 2, "abcd"),
        ("deeedbbcccbdaa", 3, "aa"),
        ("pbbcggttciiippooaais", 2, "ps"),
    ]
    for test in tests:
        s, k, ans = test[0], test[1], test[2]
        print(f"\ns = '{s}'")
        print(f"k = {k}")
        result = removeDuplicates(s, k)
        print(f"Final string after removals = '{result}'")
        passed = (ans == result)
        assert passed == True, f"Test case failed: expected '{ans}', got '{result}'"
        print(f"Pass: {passed}")
    print(f"\nDONE")

run_tests()