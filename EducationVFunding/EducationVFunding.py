import requests
import matplotlib.pyplot as plt
import pandas as pd
from geopy.geocoders import Nominatim
from census import Census
from us import states

data = pd.read_csv(
    "/Users/prathmesh/Desktop/College/CS506/ds-sen-markey-earmarks/sp24-team-b/deliverables/MidSemester/Data - NewData.csv")

censusData = pd.read_csv(
    "/Users/prathmesh/Desktop/College/CS506/ds-sen-markey-earmarks/sp24-team-b/deliverables/MidSemester/city_census_data.csv")

# Find Funding percentages for each
totalFunding = data["Amount"].sum()
data["PercentFunding"] = data["Amount"].map(lambda x: x / totalFunding)


# Function to extract city name from the given entry
def extract_city_name(entry):
    # Split the entry based on ", "
    parts = entry.split(", ")
    # Extract the first part before ", "
    city_name = parts[0]
    # Remove "CDP" or "city" from the city name if it exists
    city_name = city_name.replace(" CDP", "").replace(
        " city", "").replace(" Town", "")
    return city_name


censusData["NAME"] = censusData["NAME"].map(lambda x: extract_city_name(x))

# Combine columns into more general categories
censusData["EducationLessThanHighschool"] = censusData.apply(
    lambda row: row["education|total|no schooling completed"] +
    row["education|total|nursery school"] +
    row["education|total|kindergarten"] +
    row["education|total|1st grade"] +
    row["education|total|2nd grade"] +
    row["education|total|3rd grade"] +
    row["education|total|4th grade"] +
    row["education|total|5th grade"] +
    row["education|total|6th grade"] +
    row["education|total|7th grade"] +
    row["education|total|8th grade"] +
    row["education|total|9th grade"] +
    row["education|total|10th grade"] +
    row["education|total|11th grade"] +
    row["education|total|12th grade, no diploma"],
    axis=1)

censusData["EducationHighschool"] = censusData.apply(
    lambda row: row["education|total|regular high school diploma"] +
    row["education|total|ged or alternative credential"],
    axis=1)

censusData["EducationSomeCollege"] = censusData.apply(
    lambda row: row["education|total|some college, less than 1 year"] +
    row["education|total|some college, 1 or more years, no degree"],
    axis=1)

# Turn Education Columns into Percentages
censusData["EducationLessThanHighschool"] = censusData["EducationLessThanHighschool"] / \
    censusData["education|total"]
censusData["EducationHighschool"] = censusData["EducationHighschool"] / \
    censusData["education|total"]
censusData["EducationSomeCollege"] = censusData["EducationSomeCollege"] / \
    censusData["education|total"]
censusData["education|total|associate's degree"] = censusData["education|total|associate's degree"] / \
    censusData["education|total"]
censusData["education|total|bachelor's degree"] = censusData["education|total|bachelor's degree"] / \
    censusData["education|total"]
censusData["education|total|master's degree"] = censusData["education|total|master's degree"] / \
    censusData["education|total"]
censusData["education|total|professional school degree"] = censusData["education|total|professional school degree"] / \
    censusData["education|total"]
censusData["education|total|doctorate degree"] = censusData["education|total|doctorate degree"] / \
    censusData["education|total"]

# Find Columns of interest for Education
columns = ["NAME", "education|total", 'EducationLessThanHighschool',
           'EducationHighschool', 'EducationSomeCollege', "education|total|associate's degree", "education|total|bachelor's degree", "education|total|master's degree", "education|total|professional school degree", "education|total|doctorate degree"]

censusData = censusData[columns]

# Testing
census_city_names = set(censusData["NAME"])
for city in data["City"]:
    if city not in census_city_names:
        print(city)


# Merge the dataframes based on the 'City' column
data = data.merge(censusData, left_on='City', right_on='NAME', how='inner')
data.drop(columns=['NAME'], inplace=True)

# Calculate Money given to each education category
data["EducationLessThanHighschool"] = data["EducationLessThanHighschool"] * data["Amount"]
data["EducationHighschool"] = data["EducationHighschool"] * data["Amount"]
data["EducationSomeCollege"] = data["EducationSomeCollege"] * data["Amount"]
data["education|total|associate's degree"] = data["education|total|associate's degree"] * data["Amount"]
data["education|total|bachelor's degree"] = data["education|total|bachelor's degree"] * data["Amount"]
data["education|total|master's degree"] = data["education|total|master's degree"] * data["Amount"]
data["education|total|professional school degree"] = data["education|total|professional school degree"] * data["Amount"]
data["education|total|doctorate degree"] = data["education|total|doctorate degree"] * data["Amount"]

# Divide data into Gateway and Non-GateWay Cities
dataGateway = data[data['Gateway'] == 1]
dataNotGateway = data[data['Gateway'] == 0]

# Find category sum values
valuesGateway = [dataGateway["EducationLessThanHighschool"].sum(
), dataGateway["EducationHighschool"].sum(),
    dataGateway["EducationSomeCollege"].sum(),
    dataGateway["education|total|associate's degree"].sum(),
    dataGateway["education|total|bachelor's degree"].sum(),
    dataGateway["education|total|master's degree"].sum(),
    dataGateway["education|total|professional school degree"].sum(),
    dataGateway["education|total|doctorate degree"].sum()]

valuesNotGateway = [dataNotGateway["EducationLessThanHighschool"].sum(
), dataNotGateway["EducationHighschool"].sum(),
    dataNotGateway["EducationSomeCollege"].sum(),
    dataNotGateway["education|total|associate's degree"].sum(),
    dataNotGateway["education|total|bachelor's degree"].sum(),
    dataNotGateway["education|total|master's degree"].sum(),
    dataNotGateway["education|total|professional school degree"].sum(),
    dataNotGateway["education|total|doctorate degree"].sum()]


valuesGateway = valuesGateway / totalFunding
valuesNotGateway = valuesNotGateway / totalFunding
lables = ["Less Than High school",
          "High school", "Some College", "Associate's degree",
          "Bachelor's degree", "Master's degree", "Professional School Degree",
          "Doctorate Degree"]


# Plot for valuesGateway
# Increase figure width to accommodate rotated labels
plt.figure(figsize=(12, 6))
gateway_indices = [i for i, label in enumerate(lables) if valuesGateway[i] > 0]
gateway_values = [valuesGateway[i] for i in gateway_indices]
plt.plot(gateway_indices, gateway_values,
         marker='o', color='blue', label='Gateway')

# Plot for valuesNotGateway
not_gateway_indices = [i for i, label in enumerate(
    lables) if valuesNotGateway[i] > 0]
not_gateway_values = [valuesNotGateway[i] for i in not_gateway_indices]
plt.plot(not_gateway_indices, not_gateway_values,
         marker='o', color='green', label='Non-Gateway')

# Rotate the x-axis labels by 90 degrees
plt.xticks(range(len(lables)), lables, rotation=90)
plt.xlabel('Education Levels')
plt.ylabel('Percentage of Total Funding')
plt.title('Distribution of Funding across Education Levels')
plt.legend()
plt.grid(True)
plt.tight_layout()  # Adjust layout to prevent overlapping labels
plt.show()

print(valuesGateway)
print(valuesNotGateway)
