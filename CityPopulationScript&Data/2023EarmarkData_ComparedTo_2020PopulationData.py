#Author: Prathmesh Sonawane
#Relevant Links: https://malegislature.gov/Redistricting/MassachusettsCensusData/CityTown

#Packages
import pandas as pd
import matplotlib.pyplot as plt


#Read File Path: 
censusFile = pd.read_csv('MA-City-Populations.csv')

#Trim unneeded columns 
censusFile = censusFile.drop(columns = ['2010 Census', 'Change from 2010', '% Change', '2019 Census Estimate', 'Change from 2019 Est.', '% Change.1'])

#Add data from "City vs. Funded Requests Percentage (2023)"
cities = ['Boston', 'Worcester', 'Brockton', 'Lowell', 'Springfield', 'Lynn', 'Fitchburg', 'Revere', 'Quincy', 'Plymouth', 'Gardner', 'Haverhill', 'Randolph', 'Cheshire', 'Weymouth', 'Winchendon', 'Stoneham', 'Montague', 'Worthington', 'Beverly', 'Lawrence']
percentages = [15.2, 5.1, 3.8, 2.5, 2.5, 1.9, 1.9, 1.3, 1.3, 1.3, 1.3, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 1.3 ]
#Add a new column to censusFile for percentages of Earmark Percentages
censusFile['EarMarkPercentage'] = None

#Add the percentage to each corresponding city
for i in range (len (cities)): 
    if cities[i] in censusFile['Name'].values:
        row_indice = censusFile[censusFile['Name'] == cities[i]].index[0]
        censusFile.at[row_indice, 'EarMarkPercentage' ] = percentages[i]

#Add a column to represent population percentage
censusFile['PopulationPercentage'] = None
censusFile['2020 Census'] = censusFile['2020 Census'].str.replace(",", "")
censusFile['2020 Census'] = censusFile['2020 Census'].astype(int)
populationSum = censusFile['2020 Census'].sum()
censusFile['PopulationPercentage'] = censusFile['2020 Census'] / populationSum * 100

#Drop rows we do not have EarkMark Data for
censusFile = censusFile.dropna(subset=['EarMarkPercentage'])

#Sort rows by Earmark Percentage
censusFile = censusFile.sort_values(by='EarMarkPercentage', ascending=False)

#Optionally drop irrelevant rows
#censusFile = censusFile[:7]

#Plot Values 
plt.figure(figsize=(8, 6))
plt.scatter(censusFile['PopulationPercentage'], censusFile['EarMarkPercentage'])

#Add Names of cities here
for i, row in censusFile.iterrows():
    (plt.text(row['PopulationPercentage'], row['EarMarkPercentage'], row['Name'], fontsize=8))


# Adding labels and title
plt.xlabel('Population Percentage of MA')
plt.ylabel('Earmark Percentage of MA')
plt.title('Population vs. Earmark Percentage by City in MA')

#plt.xscale('log')
#plt.yscale('log')

# Displaying the plot
plt.grid(True)

plt.show()

