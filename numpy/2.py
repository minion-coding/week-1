import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from numpy import random

arr = random.randint(100 , size = 100)

sns.displot(arr)

plt.show()