import pandas as pd
import numpy as np

a1 = pd.DataFrame({'구': ['김','구','름'], '름': ['김','구','름'], '이': ['김','구','름']})
a1.to_csv('./result.csv')
