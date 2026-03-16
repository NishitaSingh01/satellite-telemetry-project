# Satellite Telemetry Anomaly Analysis

## Project Overview

This project focuses on analyzing satellite telemetry data to understand system behavior and identify abnormal patterns.
Telemetry data contains sensor readings collected from a system over time. By analyzing these values, we can monitor system health and detect unusual behavior.

The project uses a dataset named **data/segments.csv** which contains time-series telemetry values along with anomaly labels. Using Python and data analysis libraries, the project performs exploratory data analysis, visualization, and basic anomaly inspection.

---

## Dataset

The dataset used in this project is **data/segments.csv**.

### Columns in the dataset

* **channel** – Identifier for the telemetry channel
* **timestamp** – Time at which the data point was recorded
* **value** – Telemetry sensor reading
* **label** – Label associated with the segment
* **sampling** – Sampling information
* **anomaly** – Indicates whether the point is anomalous (1) or normal (0)
* **segment** – Segment identifier
* **train** – Indicates whether the data point belongs to the training set

The **value** column represents the telemetry measurement that is analyzed throughout the project.

---

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Scikit-learn
---

## Project Workflow

### 1. Data Loading

The dataset is loaded using pandas from the CSV file.
This step converts the raw telemetry data into a structured DataFrame for analysis.

### 2. Data Preprocessing

Basic preprocessing steps are performed:

* Converting timestamps into datetime format
* Checking dataset structure
* Reviewing statistical summaries

This helps in understanding the data before performing analysis.

### 3. Exploratory Data Analysis (EDA)

EDA is used to explore patterns and characteristics of telemetry data.

Key analyses performed:

* Understanding value ranges
* Observing trends over time
* Checking data distribution

### 4. Data Visualization

Several graphs are generated to better understand telemetry behavior:

**Telemetry Value Over Time**

* Shows how sensor readings change over time.

**Value Distribution (Histogram)**

* Displays the frequency distribution of telemetry values.

**Normal vs Anomalous Data**

* Compares normal telemetry readings with anomalous readings using anomaly labels.

Visualization helps detect unusual spikes or irregular behavior.

### 5. Anomaly Inspection

The dataset contains an **anomaly column** that identifies abnormal telemetry points.
The project separates normal and anomalous data and visualizes their differences.

Anomaly records can also be exported for further analysis.

---

## Results

The analysis helps in:

* Understanding how telemetry values behave over time
* Identifying unusual patterns in the data
* Observing how anomalous readings differ from normal readings

The generated graphs provide insights into system stability and abnormal events.

---

## Project Structure

```
satellite-telemetry-project
│
├── data
│   └── segments.csv
│
├── phase1_data_exploration.py
├── phase2_data_preprocessing.py
├── phase3_anomaly_detection.py
│
└── README.md
```

These values help analyze system behavior and detect irregular patterns that may indicate anomalies.

---

## Project Phases

### Phase 1 – Data Exploration

In this phase, exploratory data analysis (EDA) was performed to understand the dataset.

Tasks performed:

- Loaded and inspected the dataset
- Checked dataset structure and features
- Identified missing values
- Generated summary statistics
- Visualized telemetry parameters to understand distributions and trends

Script used: `phase1_data_exploration.py`



---

### Phase 2 – Telemetry Analysis & Visualization

This phase focused on analyzing telemetry parameters and visualizing patterns that may indicate anomalies.

Tasks performed:

- Created multiple graphs to visualize telemetry signals
- Compared telemetry variables across segments
- Identified unusual spikes or irregular patterns in the data

Script used: `phase2_data_preprocessing.py`

---

### Phase 3 – Logistic Regression Model

In this phase, a machine learning model was implemented to classify telemetry data.

Tasks performed:

- Prepared data for modeling
- Applied Logistic Regression for anomaly detection
- Trained the model on telemetry features
- Evaluated model performance

Script used: `phase3_anomaly_detection.py`


## Conclusion

This project demonstrates how telemetry data can be analyzed using Python to monitor system behavior and detect anomalies. By performing exploratory data analysis and visualization, it becomes easier to identify unusual patterns in time-series data.

Such techniques are useful in real-world applications including satellite monitoring, industrial systems, and IoT devices.

---

## Future Improvements

Possible future extensions include:

* Applying machine learning for automated anomaly detection
* Implementing advanced time-series models
* Creating dashboards for real-time telemetry monitoring
* Using deep learning methods for predictive maintenance

## Author

**Nishita Singh**
GitHub: https://github.com/NishitaSingh01
Developed as part of a data analysis and machine learning study on satellite telemetry data.