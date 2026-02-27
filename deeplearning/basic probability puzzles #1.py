"""
Objective
In this challenge, we practice calculating probability.

Task
In a single toss of 2 fair (evenly-weighted) 6-sided dice, find the probability of that their sum will be at most 9.

Output Format

In the editor below, submit your answer as Plain Text in the form of an irreducible fraction A/B, where A and B are both integers.

Your answer should resemble something like:

3/4  
(This is NOT the answer, just a demonstration of the answer format.)

"""


import math

total = 6 * 6

count = 0
for dice1 in range(1, 7):
    for dice2 in range(1, 7):
        if dice1 + dice2 <= 9:
            count += 1


g = math.gcd(count, total)
numerator = count // g
denominator = total // g

print(f"{numerator}/{denominator}")
