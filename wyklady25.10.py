import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

url = ""
try:
    print("pobieram plik")
    df = pd.read_csv(url)
except Exception as e:
    print ("błąd pobierania, używam danych zapasowych ")
    data = {'nazwa': ['IPA', 'Lager', 'Stout', 'Pilsner', 'Wheat', 'Porter', 'Ale', 'Bock'],
            'alkohol': [6.5, 5.0, 7.2, 4.8, 5.2, 5.8, 5.5, 6.8], 'goryczka': [65, 25, 45, 30, 15, 40, 35, 25],
            'ocena': [4.2, 3.8, 4.5, 3.9, 3.7, 4.1, 4.0, 4.3],
            'styl': ['IPA', 'Lager', 'Ciemne', 'Lager', 'Pszeniczne', 'Ciemne', 'Jasne', 'Ciemne']}
    df = pd.DataFrame(data)

# print(df)
# Statystyka numeryczna
kolumny_numeryczne = df.select_dtypes(include=[np.number]).columns

if len(kolumny_numeryczne) > 0:
    print ("Statystyki dla cech numerycznych:")
    print(df[kolumny_numeryczne].describe())
else:
    print("brak kolumn numerycznych w danych")
# print(kolumny_numeryczne)

# print(df.describe())