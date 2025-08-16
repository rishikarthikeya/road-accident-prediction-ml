import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("accident.csv")

# Example: plot accident severity counts
plt.figure(figsize=(6,4))
df["Accident_Severity"].value_counts().plot(kind="bar", color="orange")
plt.title("Accident Severity Distribution")
plt.xlabel("Severity Level")
plt.ylabel("Count")
plt.savefig("severity_distribution.png")
plt.show()

print("✅ Visualization complete - saved as severity_distribution.png")
