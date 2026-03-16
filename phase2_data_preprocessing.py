import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv("data/segments.csv")

print("Dataset loaded successfully!")
print(df.head())

#understanding the dataset
print("\nDataset Info:")
print(df.info())

print("\nColumn Names:")
print(df.columns)


#data cleaning 
# Drop duplicate rows
df = df.drop_duplicates()

# Handle missing values
df = df.dropna()

print("\nAfter cleaning:")
print(df.info())

df['timestamp'] = pd.to_datetime(df['timestamp'])

print("\nStatistical Summary:")
print(df.describe())

#plotting telemetry value over time 
plt.figure()
plt.plot(df['timestamp'], df['value'])
plt.xlabel("Time")
plt.ylabel("Telemetry Value")
plt.title("Telemetry Value over Time")
plt.show()
# distribution of telemetry values 
plt.figure()
plt.hist(df['value'], bins=30)
plt.xlabel("Telemetry Value")
plt.ylabel("Frequency")
plt.title("Distribution of Telemetry Values")
plt.show()

#visualize anomalies 
normal = df[df['anomaly'] == 0]
anomalous = df[df['anomaly'] == 1]

plt.figure()
plt.plot(normal['timestamp'], normal['value'], label='Normal')
plt.plot(anomalous['timestamp'], anomalous['value'], label='Anomaly')
plt.xlabel("Time")
plt.ylabel("Telemetry Value")
plt.title("Normal vs Anomalous Telemetry Data")
plt.legend()
plt.show()

#analize anomalies 
print("\nTotal data points:", len(df))
print("Total anomalies:", df['anomaly'].sum())

#saving the anomalies data
df[df['anomaly'] == 1].to_csv("detected_anomalies.csv", index=False)
print("Anomaly data saved successfully!")
