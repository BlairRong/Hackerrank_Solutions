"""
Objective
In this challenge, we practice calculating probability.

Task
A firm produces steel pipes in three plants.

Plant A produces 500 units per day and has a fraction defective output of 0.005.
Plant B produces 1000 units per day and has a fraction defective output of 0.008.
Plant C produces 2000 units per day and has a fraction defective output of 0.010.
At random, a pipe is selected from the day’s total production and it is found to be defective. What is the probability that it came from plant A?


3/4  
(This is NOT the answer, just a demonstration of the answer format.)

"""

import math

# Production units per day
prod_A = 500
prod_B = 1000
prod_C = 2000

# Defective fractions (as numerator over 1000 for simplicity)
# 0.005 = 5/1000, 0.008 = 8/1000, 0.010 = 10/1000
defect_rate_A_num = 5
defect_rate_B_num = 8
defect_rate_C_num = 10
denom_rate = 1000  # common denominator (not needed in final ratio)

# Equivalent "defective units" scaled by 1000 (the denominator cancels)
defective_A_scaled = prod_A * defect_rate_A_num
defective_B_scaled = prod_B * defect_rate_B_num
defective_C_scaled = prod_C * defect_rate_C_num

total_defective_scaled = defective_A_scaled + defective_B_scaled + defective_C_scaled

# Probability that a defective pipe came from plant A
numerator = defective_A_scaled
denominator = total_defective_scaled

# Simplify fraction
gcd = math.gcd(numerator, denominator)
num_simplified = numerator // gcd
den_simplified = denominator // gcd

print(f"{num_simplified}/{den_simplified}")

