"""
Objective
In this challenge, we practice calculating probability.

Task
There are 10 people about to sit down around a round table. Find the probability that  particular people will sit next to one another.

Output Format

In the editor below, submit your answer as Plain Text in the form of an irreducible fraction A/B, where A and B are both integers.

Your answer should resemble something like:

3/4  
(This is NOT the answer, just a demonstration of the answer format.)

"""


import math

# Total number of people
n = 10

# Number of ways to arrange n people around a round table: (n-1)!
total_ways = math.factorial(n - 1)

# Treat the two specific people as a block. 
# Now we have (n-1) items (the block + the other n-2 individuals) around a circle: (n-2)! arrangements.
# Within the block, the two people can be arranged in 2! = 2 ways.
favorable_ways = 2 * math.factorial(n - 2)

# Compute probability as a fraction
gcd = math.gcd(favorable_ways, total_ways)
numerator = favorable_ways // gcd
denominator = total_ways // gcd

print(f"{numerator}/{denominator}")
