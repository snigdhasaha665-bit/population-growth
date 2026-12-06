import pandas as pd
import matplotlib.pyplot as plt

data = {
    'country': ['india', 'china', 'usa',  'pakistan', 'brazil', 'nigeria', 'mexico', 'japan'],

    'population_1952' : [356, 435, 158, 42, 52, 45, 28, 94],

    'population_2000' : [1053, 1267, 282, 138, 174, 123, 100, 127],
}

df = pd.DataFrame(data)

print("original data:") 
print(df)

df['population_growth'] = (
    df['population_2000'] - df['population_1952']
)

print("\npopulation growth:")
print(df)

average = df['population_growth'].mean()

print("\naverage population growth:", average)

highest = df['population_growth'].max()

print("highest population growth:", highest)

df = df.sort_values(
    'population_growth',
    ascending=False
)

print("\nsorted data:")
print(df)

plt.figure(figsize=(10, 6))

plt.bar(
    df['country'], 
    df['population_growth'], 
    width=0.6
)

plt.xlabel('Country')
plt.ylabel('Population Growth (in millions)')

plt.title('Population Growth from 1952 to 2000')

plt.xticks(rotation=45)

plt.show()