# Q1. Given two integers A and B. Your task is to print the larger of the two
# numbers. Input Format: First line: Integer A Next line: Integer B Output
# Format: Print the larger number Constraints: -1000 <= A,B <= 1000 Sample
# Input: 3 4 Sample Output: 4

# a = int(input())
# b = int(input())

# print(max(a, b))

# a = int(input())
# b = int(input())

# if a > b:
#     print(a)
# else:
#     print(b)

# Q2. Given an integer N. Print all numbers from 1 to N without spaces. Input
# Format: First line: Integer N Output Format: Print numbers from 1 to N
# (no spaces) Constraints: 1 <= N <= 1000 Sample Input: 3 Sample Output:
# 123

# n = int(input())

# print(*range(1, n + 1), sep="")

# n = int(input())

# for i in range(1, n + 1):
#     print(i, end="")

# Q3. Airport security has confiscated items each having risk value 0, 1, or
# 2. Your task is to sort the items based on their risk values in ascending
# order. Input Format: First line: Integer N (number of items) N lines
# follow each containing 0, 1, or 2 Output Format: Print the sorted
# sequence Constraints: 1 <= N <= 1000 0 <= arr[i] <= 2 Sample Input: 7 1 0
# 2 0 1 0 2 Sample Output: 0 0 0 1 1 2 2

# import sys


# def solve():
#     # Reading input efficiently for competitive programming
#     input_data = sys.stdin.read().split()

#     if not input_data:
#         return

#     n = int(input_data[0])
#     items = input_data[1:]

#     # Step 1: Count the occurrences of each risk value
#     c0 = items.count("0")
#     c1 = items.count("1")
#     c2 = items.count("2")

#     # Step 2: Create a list containing the sorted values
#     # We repeat the string '0' c0 times, '1' c1 times, etc.
#     result = (["0"] * c0) + (["1"] * c1) + (["2"] * c2)

#     Step 3: Join the list into a single string separated by spaces and print
#     print(" ".join(result))
#     print(*result)


# solve()

