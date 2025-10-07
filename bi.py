def longest_con_ones(n):

    count = 0
    while n > 0:
        n = (n & (n << 1))
        count += 1
    return count

number = 56
length = longest_con_ones(number)
print(f"Enter your number: {number}")
print(f"Longest consecutive 1's length: {length}")
