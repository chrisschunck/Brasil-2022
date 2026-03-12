import numpy
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("partidas_brasil.csv", parse_dates=["Data"])

print(df.head())

media_gols = df["Gols do Brasil"].mean()
print(f"Média de gols do Brasil por partida: {media_gols:.2f}")

plt.figure(figsize=(10,5))
plt.plot(df["Data"], df["Gols do Brasil"], marker="o", linestyle="-", color="green", label="Gols por partida")

plt.axhline(y=media_gols, color="red", linestyle="--", label=f"Média: {media_gols:.2f}")

plt.title("Gols do Brasil por partida (Copa 2022 + Eliminatórias)")
plt.xlabel("Data da partida")
plt.ylabel("Gols do Brasil")
plt.xticks(rotation=45)
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.show()

print("Grafico gols Brasil por adversário: ")

plt.figure(figsize=(12,6))
plt.bar(df["Adversário"], df["Gols do Brasil"], color="green")

plt.title("Gols do Brasil por adversário (Copa 2022 + Eliminatórias)")
plt.xlabel("Adversário")
plt.ylabel("Gols do Brasil")
plt.xticks(rotation=45, ha="right")
plt.grid(axis="y")

plt.tight_layout()
plt.show()