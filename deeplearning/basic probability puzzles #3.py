"""
Objective
In this challenge, we practice calculating probability.

Task
There are 3 urns: X, Y and Z.

Urn X contains 4 red balls and 3 black balls.
Urn Y contains 5 red balls and 4 black balls.
Urn Z contains 4 red balls and 4 black balls.
One ball is drawn from each urn. What is the probability that the 3 balls drawn consist of 2 red balls and 1 black ball?
Output Format

In the editor below, submit your answer as Plain Text in the form of an irreducible fraction A/B, where A and B are both integers.

Your answer should resemble something like:

3/4  
(This is NOT the answer, just a demonstration of the answer format.)

"""

import math

red_x, black_x = 4, 3
red_y, black_y = 5, 4
red_z, black_z = 4, 4

total_x = red_x + black_x
total_y = red_y + black_y
total_z = red_z + black_z

# calculate 2 red 1 black 
# situation1: black from X
fav1 = black_x * red_y * red_z
# situation2: black from Y
fav2 = red_x * black_y * red_z
# situation3: black from Z
fav3 = red_x * red_y * black_z

fav = fav1 + fav2 + fav3
total = total_x * total_y * total_z

g = math.gcd(fav, total)
numerator = fav // g
denominator = total // g

print(f"{numerator}/{denominator}")
