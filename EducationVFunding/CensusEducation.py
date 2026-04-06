import requests
import matplotlib.pyplot as plt
import pandas as pd
from geopy.geocoders import Nominatim
from census import Census
from us import states


censusData = pd.read_csv(
    "/Users/prathmesh/Desktop/College/CS506/ds-sen-markey-earmarks/sp24-team-b/deliverables/MidSemester/city_census_data.csv")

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

# Find Columns of interest for Education
columns = ["NAME", "education|total", 'EducationLessThanHighschool',
           'EducationHighschool', 'EducationSomeCollege', "education|total|associate's degree", "education|total|bachelor's degree", "education|total|master's degree", "education|total|professional school degree", "education|total|doctorate degree"]

censusData = censusData[columns]

# Calculate variables
totalEducation = censusData["education|total"].sum()
totalLessThanHighschool = censusData['EducationLessThanHighschool'].sum(
) / totalEducation
totalHighschool = censusData['EducationHighschool'].sum() / totalEducation
totalSomeCollege = censusData['EducationSomeCollege'].sum() / totalEducation
totalAssociatesDegree = censusData["education|total|associate's degree"].sum(
) / totalEducation
totalBachelorsDegree = censusData["education|total|bachelor's degree"].sum(
) / totalEducation
totalMastersDegree = censusData["education|total|master's degree"].sum(
) / totalEducation
totalProfessionalDegree = censusData["education|total|professional school degree"].sum(
) / totalEducation
totalDoctorateDegree = censusData["education|total|doctorate degree"].sum(
) / totalEducation

listOfValues = [totalLessThanHighschool, totalHighschool,
                totalSomeCollege, totalAssociatesDegree, totalBachelorsDegree, totalMastersDegree, totalProfessionalDegree, totalDoctorateDegree]

lables = ["Less Than High school",
          "High school", "Some College", "Associate's degree",
          "Bachelor's degree", "Master's degree", "Professional School Degree",
          "Doctorate Degree"]

# Below is data I found in my previous Education Analysis
valuesGateway = [0.04936009, 0.08989166, 0.05165808, 0.02549968, 0.05817224, 0.02827925,
                 0.00473276, 0.00409671]
valuesNotGateway = [0.07266219, 0.1723162,  0.10365551, 0.04871386, 0.15631322, 0.09278515,
                    0.01935032, 0.02251308]

listOfNewValues = [x + y for x, y in zip(valuesGateway, valuesNotGateway)]

# Plot
plt.figure(figsize=(12, 6))
plt.plot(range(len(lables)), listOfValues,
         marker='o', color='blue', label='Expected Percentages')
plt.plot(range(len(lables)), listOfNewValues,
         marker='o', color='red', label='True Percentages')

# Set x-axis tick labels
plt.xticks(range(len(lables)), lables, rotation=45)
plt.xlabel('Education Levels')
plt.ylabel('Total Funding')
plt.title('Comparison of True and Expected Funding Towards Various Education Levels')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
