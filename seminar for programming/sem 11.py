#import panda as pd
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

# exercise 1:
A = random.rand()
print(A)

# exercise 2:
B = random.randint(10, 51, size=(3, 3))
print(B)

# exercise 3:
A = random.rand(100)
sns.histplot(A, bins=10)
plt.show()