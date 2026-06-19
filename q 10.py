import pandas as pd
import numpy as np

df = pd.DataFrame(np.random.randint(-10,10,(10,4)))

print(df)

df.style.map(
    lambda x:'color:red' if x<0 else 'color:black'
)

