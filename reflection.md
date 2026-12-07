Task 3 Data Reflection:

% python3.15 hw4.py inputs/task2_a.ops:

['hw4.py', 'inputs/task2_a.ops']
Filter: Education.High School or Higher lt 80.0 ( 767 entries)

2014 Income.Persons Below Poverty Level percentage: 21.100676702881707 

"python3.15 hw4.py inputs/task2_a.ops" filters out all the counties where at least 80% of the population received a high school education or higher.

------------------------------------------------------

% python3.15 hw4.py inputs/task2_b.ops:

['hw4.py', 'inputs/task2_b.ops']
Filter: Education.Bachelor's Degree or Higher gt 40.0 ( 124 entries)

2014 Income.Persons Below Poverty Level percentage: 11.066258634774899 

"python3.15 hw4.py inputs/task2_b.ops" similarly filters out all the counties where at least 40% of the population received a bachelor's degree or higher.

------------------------------------------------------

% python3.15 hw4.py inputs/task2_c.ops:

['hw4.py', 'inputs/task2_c.ops']
Filter: Ethnicities.Asian Alone gt 40.0 ( 3143 entries)

2014 Income.Persons Below Poverty Level percentage: 15.366286413307403 

"python3.15 hw4.py inputs/task2_c.ops" filters specifically for counties where asian ethnicities are at least 40% of the population.

------------------------------------------------------

% python3.15 hw4.py inputs/task2_d.ops:

['hw4.py', 'inputs/task2_d.ops']
Filter: Ethnicities.Asian Alone lt 40.0 ( 3143 entries)

2014 Income.Persons Below Poverty Level percentage: 15.366286413307403 

"python3.15 hw4.py inputs/task2_d.ops" filters specifically for counties where asian ethnicities are below 40% of the population.


A county level association cannot establish a causal explanation because we are only gathering data from a specific time and not a progression.

One limitation of the dataset is what I said before, where it would be more accurate if data is taken overtime so we see how population changes.