"""
Objective
In this challenge, we practice calculating probability.

Task
Bag1 contains 4 red balls and 5 black balls.
Bag2 contains 3 red balls and 7 black balls.

One ball is drawn from the Bag1 , and 2 balls are drawn from Bag2. Find the probability that 2 balls are black and 1 ball is red.

Output Format

In the editor below, submit your answer as Plain Text in the form of an irreducible fraction A/B, where A and B are both integers.

Your answer should resemble something like:

3/4  
(This is NOT the answer, just a demonstration of the answer format.)

"""


import math

red1, black1 = 4, 5
total1 = red1 + black1


red2, black2 = 3, 7
total2 = red2 + black2

total2_comb = math.comb(total2, 2)


fav1 = red1 * math.comb(black2, 2)              

fav2 = black1 * math.comb(red2, 1) * math.comb(black2, 1)

fav = fav1 + fav2

total = total1 * total2_comb


g = math.gcd(fav, total)
numerator = fav // g
denominator = total // g

print(f"{numerator}/{denominator}")
