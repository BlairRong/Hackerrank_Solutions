"""
Objective
In this challenge, we practice calculating probability.

Task
Bag X contains 5 white balls and 4 black balls. Bag Y contains 7 white balls and 6 black balls. You draw 1 ball from bag X and, without observing its color, put it into bag Y. Now, if a ball is drawn from bag Y, find the probability that it is black.
Output Format

In the editor below, submit your answer as Plain Text in the form of an irreducible fraction A/B, where A and B are both integers.

Your answer should resemble something like:

3/4  
(This is NOT the answer, just a demonstration of the answer format.)

"""

import math

# Initial ball counts
# Bag X: white, black
white_X, black_X = 5, 4
total_X = white_X + black_X

# Bag Y: white, black before transfer
white_Y, black_Y = 7, 6

# Case 1: transfer a white ball from X to Y
white_Y_1 = white_Y + 1
black_Y_1 = black_Y
total_Y_1 = white_Y_1 + black_Y_1
prob_black_given_white = black_Y_1 / total_Y_1

# Case 2: transfer a black ball from X to Y
white_Y_2 = white_Y
black_Y_2 = black_Y + 1
total_Y_2 = white_Y_2 + black_Y_2
prob_black_given_black = black_Y_2 / total_Y_2

# Probabilities of each transfer
prob_white_from_X = white_X / total_X
prob_black_from_X = black_X / total_X

# Total probability (as fractions)
# Numerator: (white_X * black_Y_1) + (black_X * black_Y_2)
# Denominator: total_X * total_Y_1  (but careful: total_Y_1 == total_Y_2 == 14)
# Since total_Y_1 = total_Y_2 = 14, denominator = total_X * 14
numerator = white_X * black_Y_1 + black_X * black_Y_2   # 5*6 + 4*7 = 30+28=58
denominator = total_X * total_Y_1                        # 9 * 14 = 126

# Simplify fraction
gcd = math.gcd(numerator, denominator)
num_simplified = numerator // gcd
den_simplified = denominator // gcd

print(f"{num_simplified}/{den_simplified}")

