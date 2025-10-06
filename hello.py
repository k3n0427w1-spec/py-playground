import pandas as pd
import matplotlib.pyplot as plt

# テスト用データ
data = [
    {"artist": "Future", "streams": 120},
    {"artist": "Lil Baby", "streams": 95},
    {"artist": "Kendrick Lamar", "streams": 130},
]
df = pd.DataFrame(data)

print(df)

df.plot(kind="bar", x="artist", y="streams", title="Demo Streams")
plt.tight_layout()
plt.show()
