"""
Created on Mon Apr 15 06:26:39 2024

@author: Gayal c
"""
"""
#Client: One of the leading companies in solar power generation

#Business Problem: Manual inspection limitations lead to undetected defects, decreasing energy production and Systems

#Business Objective: Maximise energy production and system reliability through efficient defect detection

#Business Constraint: Minimize resource utilization Maximizing energy production and system reliability

# Success criteria:

#       Business success criteria: Increase in energy production efficiently by at least 10% and improvement in system reliability
with a 20% reduction in downtime
#        Machine Learning success criteria: Achieve an accuracy of at least 95%
#        Economic success criteria: Reduction in maintenance costs by 15% and Increase in return on investment (ROI) by 20%
through improved efficiency

DATA COLLECTION:-

Time: Time in seconds, average sampling T_s=9.9989 μs.
Ipv: PV array current measurement. 
Vpv: PV array voltage measurement.  
Vdc: DC voltage measurement. 
ia, ib, ic: 3-Phase current measurements. 
va, vb, vc: 3-Phase voltage measurements.
Iabc: Current magnitude.  
If: Current frequency.
Vabc: Voltage magnitude.  
Vf: Voltage frequency.	
Defecitive/Non Defective: {0: Non-Defective, 1: Defective}

"""

# CODE MODULARITY IS EXTREMELY IMPORTANT
# Import the libraries

import pandas as pd  # Importing pandas library for data manipulation
import numpy as np  # Importing numpy library for numerical operations
import matplotlib.pyplot as plt  # Importing matplotlib library for data visualization
import seaborn as sns  # Importing seaborn library for statistical data visualization
import matplotlib.pyplot as plt


import dtale
import sweetviz as sv


# MySQL Database connection

from sqlalchemy import create_engine

df = pd.read_excel(r"C:\Users\gayal\Downloads\Solar Power Generation Prediction Model\Solar Power Generation Prediction Model\GPVS-Faults.xlsx",sheet_name="Sheet2")

# Remove trailing space from column name
df.rename(columns={'Defective/Non Defective ': 'Defective/Non Defective'}, inplace=True)


# Creating engine which connect to MySQL
user = 'root' # user name
pw = 'root' # password
db = 'solar_project' # database

# creating engine to connect database
engine = create_engine(f"mysql+pymysql://{user}:{pw}@localhost/{db}")

# Dumping data into database 
df.to_sql('gpvs_faults', con=engine, if_exists='replace', chunksize=1000, index=False)

# Loading data from database
sql = 'SELECT * FROM gpvs_faults'

datadf = pd.read_sql_query(sql, con=engine)

print(datadf)

# Display the dimensions of the dataset
print("Dimensions of the dataset:", df.shape)

# Display the first few rows of the dataset
print(df.head())


# Summary statistics
print(df.describe())

# Check for missing values
print(df.isnull().sum())


df_preprocess = df.copy()

# Check if the duplicate DataFrame is created successfully
print(df_preprocess.head())

#---First Moment Business Decision / Measures of Central Tendency-----------------------------------

# Iterate over each column (feature) in the DataFrame
for column in df_preprocess.columns:
    if df_preprocess[column].dtype in ['int64', 'float64']:  # Check if the column contains numerical data
        # Calculate mean, median, and mode
        mean = df_preprocess[column].mean()
        median = df_preprocess[column].median()
        mode = df_preprocess[column].mode().iloc[0]  # Mode returns a Series, so we need to extract the first value
        
        # Print results
        print(f"Statistics for '{column}':")
        print(f"Mean: {mean}")
        print(f"Median: {median}")
        print(f"Mode: {mode}\n")
        
        
"""
Time: The mean, median, and mode of the 'Time' feature indicate that the experiments were conducted over a period where the average, middle, and most frequent times are around 6.63, 6.50

Current Measurements (Ipv, ia, ib, ic): The mean values for current measurements ('Ipv', 'ia', 'ib', 'ic') are close to zero, indicating balanced positive and negative currents. The medians are also close to zero, suggesting symmetric distributions.

Voltage Measurements (Vpv, Vdc, va, vb, vc): The mean values for voltage measurements ('Vpv', 'Vdc', 'va', 'vb', 'vc') are around 91.98, 137.08, 0.66, 1.03, and 0.75, respectively. These values provide insights into the average voltage levels across different components of the system.

Frequency Measurements (If, Vf): The mean frequency values for current ('If') and voltage ('Vf') are close to 50 Hz, which is typical for AC power systems. The medians and modes also confirm this central tendency.

Defective/Non-Defective: The mean, median, and mode of the 'Defective/Non-Defective' feature indicate that there is a higher proportion of non-defective instances in the dataset (since the values are closer to 1).

These insights provide a basic understanding of the central tendency of each feature in the dataset. Further analysis and modeling can leverage these insights to make informed decisions about system performance, fault detection, and maintenance strategies in the solar power generation context
"""        


#---Second Moment Business Decision / Measures of Dispersion--------------------------------------------------

# Iterate over each column (feature) in the DataFrame
for column in df_preprocess.columns:
    if df_preprocess[column].dtype in ['int64', 'float64']:  # Check if the column contains numerical data
        # Calculate standard deviation, range, and variance
        stddev = df_preprocess[column].std()
        feature_range = df_preprocess[column].max() - df_preprocess[column].min()
        variance = df_preprocess[column].var()
        
        # Print results
        print(f"Measures of Dispersion for '{column}':")
        print(f"Standard Deviation: {stddev}")
        print(f"Range: {feature_range}")
        print(f"Variance: {variance}\n")
 
"""

Time:
--Statistical Insight: The standard deviation of approximately 3.93 seconds indicates the spread or variability in the duration of experiments. The range of around 14.37 seconds shows the difference between the longest and shortest experiment durations.
--Business Insight: Variability in experiment durations is important for scheduling and improving procedures. A wide range of durations may signal inconsistencies in conditions or procedures, which could affect reliability. By pinpointing and addressing these factors, researchers can enhance the consistency and reliability of their experiments, leading to stronger scientific findings.

Current Measurements (Ipv, ia, ib, ic):
--Statistical Insight: The standard deviations for current measurements ('Ipv', 'ia', 'ib', 'ic') provide insights into the variability or fluctuations in current values. The ranges indicate the span of current values observed in the dataset.
--Business Insight: Variability in current measurements could indicate fluctuations in system performance or electrical behavior, which may require further investigation to ensure stable operation and efficiency of the PV system.

Voltage Measurements (Vpv, Vdc, va, vb, vc):
--Statistical Insight: The standard deviations and ranges for voltage measurements ('Vpv', 'Vdc', 'va', 'vb', 'vc') highlight the dispersion or variability in voltage levels across different components of the PV system.
--Business Insight: Variability in voltage levels could impact the efficiency and reliability of the PV system, necessitating monitoring and maintenance to ensure consistent performance and minimize potential issues such as voltage fluctuations or irregularities.

Frequency Measurements (If, Vf):
--Statistical Insight: The standard deviation and range for frequency measurements ('If', 'Vf') indicate the variability or spread in frequency values observed in the dataset.
--Business Insight: Understanding the variability in frequency values is crucial for assessing the stability and compatibility of the PV system with the grid. Deviations from standard frequency ranges may indicate potential issues requiring attention to maintain system reliability and performance

"""        

#---Third Moment Business Decision / Skewness-------------------------------------- 
       
# Iterate over each column (feature) in the DataFrame
for column in df_preprocess.columns:
    if df_preprocess[column].dtype in ['int64', 'float64']:  # Check if the column contains numerical data
        # Calculate skewness
        skewness = df_preprocess[column].skew()
        
        # Print feature name and skewness
        print(f"\nSkewness of '{column}': {skewness}")

"""
--Features such as 'Time', 'Ipv', 'Vpv', 'Vdc', 'ia', 'ib', 'ic', 'va', 'vb', 'vc', and 'Defective/Non Defective' show skewness values close to zero, suggesting symmetric distributions. This symmetry indicates balanced data around the mean, potentially signifying stability and consistency. In a business context, this could imply consistent performance or evenly distributed defects, which are often desirable.
-- Skewness tells us if our data is balanced or if it leans more towards one side.
--On the other hand, 'Iabc', 'If', 'Vabc', and 'Vf' display significantly high positive skewness, indicating right-skewed distributions with longer tails on the right. This skewness might hint at the presence of outliers or extreme values, potentially signaling anomalies like irregularities in current or voltage. Such insights could prompt further investigation and corrective actions to ensure system reliability."""    
"""
Skewness measures the asymmetry of the distribution of values in a feature. Here's a brief interpretation:

Features like 'Time', 'Ipv', 'ia', 'ib', 'ic', 'va', 'vb', and 'vc' have skewness values close to zero, indicating relatively symmetric distributions.
Features such as 'Vpv', 'Vdc', 'If', and 'Vf' have skewness values significantly different from zero, indicating skewed distributions.
'Iabc', 'Vabc', and 'Defective/Non Defective' have high skewness values, indicating highly skewed distributions.
Skewness can impact the performance of certain machine learning algorithms, especially those sensitive to the distribution of data. Depending on your analysis objectives and the algorithms you plan to use, you might need to address skewness through techniques like data transformation (e.g., logarithmic transformation) or feature engineering


""" 

#---Fourth Moment Business Decision / Kurtosis-----------------------------------------------------

# Read the data into a DataFrame (assuming the data is stored in a variable named df_preprocess)
data = df_preprocess

# Create an empty dictionary to store kurtosis values
kurtosis_dict = {}

# Loop through each column in the DataFrame
for column in data.columns:
    # Calculate kurtosis for the column
    kurtosis_value = data[column].kurtosis()
    
    # Store the kurtosis value in the dictionary
    kurtosis_dict[column] = kurtosis_value

# Print the kurtosis values for each feature
for feature, kurtosis_value in kurtosis_dict.items():
    print(f"Kurtosis of '{feature}': {kurtosis_value}")

"""
Platykurtic Distributions (Negative Kurtosis):

Features: 'Time', 'Ipv', 'Vpv', 'Vdc', 'ia', 'ib', 'ic', 'va', 'vb', 'vc', 'Defective/Non Defective'
Characteristics:
Thinner tails and fewer extreme values than a normal distribution.
Less peaked and have lighter tails compared to a normal distribution.
Business Implications:
Indicates relatively low variability and less susceptibility to extreme values or outliers.
Actions:
Focus on maintaining stability and consistency in these features.
Leptokurtic Distributions (Positive Kurtosis):

Features: 'Iabc', 'If', 'Vabc', 'Vf'
Characteristics:
Heavier tails and more extreme values compared to a normal distribution.
More peaked and have heavier tails compared to a normal distribution.
Business Implications:
Indicates higher variability and greater susceptibility to extreme fluctuations.
Actions:
Identify and manage outliers or extreme values to ensure system stability and reliability.
Apply further analysis techniques such as outlier detection and data transformation if needed.



"""
#Auto EDA with D-tale

d = dtale.show(df_preprocess)
d.open_browser()


#Auto EDA with Sweetwiz

s = sv.analyze(df_preprocess)
s.show_html()


#---Graphical Representation-----------------------------------------------------------------------

#--Histogram

# Assuming your DataFrame is named df_preprocess and contains only numerical columns
numerical_columns = df_preprocess.select_dtypes(include=['int', 'float']).columns

# Create subplots for histograms in a grid of 3 rows and 5 columns
fig, axes = plt.subplots(3, 5, figsize=(15, 10))
fig.suptitle('Histograms of Numerical Variables')

# Flatten the axes array to iterate over each subplot
axes = axes.flatten()

# Iterate over numerical columns and create histograms
for i, column in enumerate(numerical_columns):
    df_preprocess[column].hist(ax=axes[i], bins=20)
    axes[i].set_title(column)
    axes[i].set_xlabel('Value')
    axes[i].set_ylabel('Frequency')

# Hide the empty subplots
for j in range(len(numerical_columns), len(axes)):
    axes[j].axis('off')

plt.tight_layout()
plt.show()

"""

--The "Time" histogram displays a right-skewed distribution, indicating that most measurements are clustered towards the lower end, with a few instances having significantly higher values.
--The second histogram, labeled "Ipv":

        Distribution: Left-skewed.
        Observation: Data is clustered more towards the right side of the histogram, with a longer tail extending towards the left. This suggests a few instances where the IPV was notably lower than most other measurements.

--The "Vpv" histogram shows a bell-shaped or approximately normal distribution. This implies that the Vpv measurements are centered around the mean, with values evenly distributed on both sides.

--The fourth histogram, labeled "Vdc":

Distribution: Right-skewed.
Observation: Data is clustered more towards the left side of the histogram, with a longer tail extending towards the right. This suggests a few instances where the Vdc was notably higher than most other measurements.

--The fifth histogram, labeled "ia":

Distribution: Uniform.
Observation: Data is spread evenly across the range of the histogram, indicating no particular value of "ia" that is more common than others.

--Histogram for "ib":

Spread: Spread is hard to discern visually due to the limited number of bars.
Shape: The histogram shows a left-skewed distribution, with a tail extending towards lower values.
Outliers: Identifying outliers is challenging with the limited data points, but there might be a potential outlier on the lower end.
Skewness: It's left-skewed, indicating that higher values are more frequent.

--Histogram for "ic":

Spread: Spread is hard to discern visually due to the limited number of bars.
Shape: The histogram appears right-skewed, with a tail extending towards higher values. There might be a small peak around the center.
Outliers: It's challenging to identify outliers definitively due to the limited data points, but there could be a potential outlier on the higher end.
Skewness: It's right-skewed, indicating that lower values are more frequent.

--Histogram for "va":

Spread: Spread is hard to discern visually due to the limited number of bars.
Shape: The histogram seems to be bimodal, displaying two distinct peaks around different values.
Outliers: It's challenging to identify outliers definitively due to the limited data points.
Skewness: Not applicable due to the bimodal distribution.

Ninth histogram, titled "vb":

Spread: Difficult to determine due to limited bars, but possibly wider spread based on axis range.
Shape: Left-skewed with tail towards lower values.
Outliers: Potential outlier on lower end.
Skewness: Left-skewed, more frequent higher values.
Tenth histogram, titled "VC":

Spread: Difficult to determine due to limited bars.
Shape: Right-skewed with tail towards higher values.
Outliers: Potential outlier on higher end.
Skewness: Right-skewed, more frequent lower values.
Eleventh histogram, titled "labc":

Spread: Difficult to determine due to limited bars, but possibly wider spread based on axis range.
Shape: Uniform distribution.
Outliers: Difficult to determine due to limited data points.
Skewness: Not applicable, uniform distribution.
Twelfth histogram, titled "If":

Spread: Difficult to determine due to limited bars, possibly wider spread based on axis range.
Shape: Right-skewed with tail towards higher values.
Outliers: Potential outlier on higher end.
Skewness: Right-skewed, more frequent lower values.
Thirteenth histogram, titled "Vabc":

Spread: Difficult to determine due to limited bars.
Shape: Right-skewed with tail towards higher values.
Outliers: Potential outlier on higher end.
Skewness: Right-skewed, more frequent lower values.
Fourteenth histogram, titled "Vf":

Spread: Difficult to determine due to limited bars, possibly wider spread based on axis range.
Shape: Left-skewed with tail towards lower values.
Outliers: Potential outlier on lower end.

"""

#--BOX-PLOT

# Setting up the figure and axes
fig, axes = plt.subplots(5, 3, figsize=(8, 10))
axes = axes.flatten()

# Plotting box plots for each numerical variable
for i, column in enumerate(df_preprocess.columns):
    sns.boxplot(y=df_preprocess[column], ax=axes[i], orient='v')
    axes[i].set_title(column)
    axes[i].set_xlabel('')

# Adjusting layout
plt.tight_layout()
plt.show()


#--Correlation Heatmap

# Calculate the correlation matrix
correlation_matrix = df_preprocess.corr()

# Create a heatmap
plt.figure(figsize=(10, 8))
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
plt.title('Correlation Heatmap')
plt.show()

"""
Strong positive correlation (close to 1.0): There are no strong positive relationships between variables.

Weak positive correlation (between 0.5 and 1.0):

Vpv and Vdc might move together a bit (0.47).
Labc and VC might change together somewhat (0.41).
Weak negative correlation (between -0.5 and -1.0):

Time and Ipv might have opposite trends (-0.66), meaning when Time increases, Ipv decreases, and vice versa.
There might be similar relationships between Time and Vdc (-0.28).
Vpv might decrease as ia increases (-0.43), and similar relationships could exist between Vdc and ib/vb.
Relationships between variables:

Vpv and Vdc might change together a bit.
Labc and VC might change together somewhat.
Time and Ipv might have opposite trends.
Vpv might decrease as ia increases.
Multicollinearity:

The heatmap shows some weak correlations, but it's hard to definitively assess multicollinearity with just this information.
To check for multicollinearity more accurately, you can use techniques like Variance Inflation Factor (VIF) or eigenvalues of the correlation matrix.


"""
#---Count-plot

plt.figure(figsize=(8, 6))
sns.countplot(x='Defective/Non Defective', data=df_preprocess)
plt.title('Distribution of Defective/Non Defective Classes')
plt.xlabel('Class')
plt.ylabel('Count')
plt.show()

# Show the plot
plt.show()

# There were 10000 data which is  0: Non-Defective and There were 20000 data which is 1: Defective


#---Feature distribution plot

numerical_columns = df_preprocess.select_dtypes(include=['float64', 'int64'])

# Set up the figure and axes
fig, axes = plt.subplots(nrows=3, ncols=5, figsize=(15, 10))

# Flatten axes for easy iteration
axes = axes.flatten()

# Plot distribution for each numerical feature
for i, column in enumerate(numerical_columns.columns):
    sns.histplot(df_preprocess[column], ax=axes[i], kde=True)
    axes[i].set_title(f'Distribution of {column}')
    axes[i].set_xlabel('')
    axes[i].set_ylabel('')

# Adjust layout
plt.tight_layout()
plt.show()

"""
Time:

Distribution: Right-skewed, meaning most values are on the left side with some outliers on the right.
Ipv:

Distribution: Left-skewed, most values are on the right side with some outliers on the left.
Vpv:

Distribution: Appears normally distributed, clustered around the center.
Vdc:

Distribution: Right-skewed, most values are on the left side with some outliers on the right.
ib:

Distribution: Hard to tell due to limited data, but it might have a left skew.
vb:

Distribution: Left-skewed, most values are on the right side with some outliers on the left.
labc:

Distribution: Uniform, meaning values are evenly spread out.
Vabc:

Distribution: Right-skewed, most values are on the left side with some outliers on the right.
Vf:

Distribution: Left-skewed, most values are on the right side with some outliers on the left.

"""


# Plotting the distribution of classes