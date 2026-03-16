import pandas as pd  
import matplotlib.pyplot as plt # type: ignore


#loading dataset
df= pd.read_csv("data/segments.csv")
print("First Five Attributes")
print(df.head())
print(df.shape)
print(df.columns)

#checking the info of the dataset 
df.info()

# Pick one channel for analysis
channel_id = df['channel'].unique()[0]
ch_df = df[df['channel'] == channel_id]

print("Selected Channel:", channel_id)
print(ch_df.head())

#sorting according to the timestamp 
ch_df = ch_df.sort_values(by='timestamp')

print("Min value:", ch_df['value'].min())
print("Max value:", ch_df['value'].max())
print("Mean value:", ch_df['value'].mean())
print("Std deviation:", ch_df['value'].std())

'''
plt.figure(figsize=(10,4))
plt.plot(ch_df['timestamp'], ch_df['value'])
plt.xlabel("Timestamp")
plt.ylabel("Telemetry Value")
plt.title(f"Telemetry Data for Channel {channel_id}")
plt.show()
'''

# Downsample the data for faster plotting
down_sampling_factor = 100 # Adjust this factor to control the level of downsampling
ch_df_downsampled = ch_df.iloc[::down_sampling_factor, :]

plt.figure(figsize=(10,4))
plt.plot(ch_df_downsampled['timestamp'], ch_df_downsampled['value'])
plt.xlabel("Timestamp")
plt.ylabel("Telemetry Value")
plt.title(f"Telemetry Data for Channel {channel_id} (Downsampled by {down_sampling_factor})")
plt.show()



mean = ch_df['value'].mean()
std = ch_df['value'].std()

upper_limit = mean + 3 * std
lower_limit = mean - 3 * std

def health_status(val):
    if val > upper_limit or val < lower_limit:
        return "WARNING"
    else:
        return "NORMAL"

# Test on latest value
latest_value = ch_df['value'].iloc[-1]
print("Latest value:", latest_value)
print("Health Status:", health_status(latest_value))
