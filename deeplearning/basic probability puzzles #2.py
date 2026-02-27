"""
Objective
In this challenge, we practice calculating probability.

Task
For a single toss of 2 fair (evenly-weighted) dice, find the probability that the values rolled by each die will be different and their sum is 6 .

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
        if dice1 != dice2 and dice1 + dice2 == 6:
            count += 1


g = math.gcd(count, total)
numerator = count // g
denominator = total // g


print(f"{numerator}/{denominator}")

