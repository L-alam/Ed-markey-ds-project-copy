import pandas as pd
import matplotlib.pyplot as plt

# Read the data files
city_census_data = pd.read_csv("/Users/duartealbuquerque/Desktop/city_census_data_dp.csv")
project_data = pd.read_csv("/Users/duartealbuquerque/Desktop/Data - Data.csv")

# Add a new column 'Gateway' with default value 0 to city_census_data
city_census_data['Gateway'] = 0

# Iterate over each project
for _, project in project_data.iterrows():
    city_name = project['City']

    # Find corresponding city in city census data
    city_rows = city_census_data[city_census_data['NAME'].str.contains(str(city_name), case=False, na=False)]

    # Update 'Gateway' column in city_census_data based on project_data
    if not city_rows.empty:
        if project['Gateway'] == 1:
            city_census_data.loc[city_rows.index, 'Gateway'] = 1

# Demographic columns of interest
demographic_columns = [
    'race|total|hisp',
    'race|total|not hisp|white',
    'race|total|not hisp|black',
    'race|total|not hisp|asian',
    'race|total|hisp', # Note: 'race|total|hisp' is repeated in the list because it appears twice in the new file
]

# Function to map projects to cities and sum amounts
def map_projects_to_cities(project_data, city_census_data):
    # Initialize a dictionary to store total amounts per city
    city_amounts = {}

    # Iterate over each project
    for _, project in project_data.iterrows():
        city_name = project['City']

        # Find corresponding city in city census data
        city_row = city_census_data[city_census_data['NAME'].str.contains(str(city_name), case=False, na=False)]

        # If city exists in census data
        if not city_row.empty:
            city_name = city_row['NAME'].values[0]

            # Get population of the city
            population = city_row['race|total'].values[0]

            # Extract amount from project data
            amount = project['Amount']

            # Update city_amounts dictionary with the amount for this city
            if city_name not in city_amounts:
                city_amounts[city_name] = {'total_amount': 0, 'population': population}
                for demographic_column in demographic_columns:
                    city_amounts[city_name][demographic_column] = 0
            city_amounts[city_name]['total_amount'] += amount

            # Update city_amounts dictionary with the count for each demographic
            for demographic_column in demographic_columns[:-1]:
                city_amounts[city_name][demographic_column] += city_row[demographic_column].values[0]

    return city_amounts

# Function to calculate dollar per demographic person spent
def calculate_dollar_per_demographic(city_amounts):
    # Initialize a dictionary to store dollar per demographic
    dollar_per_demographic = {}

    # Calculate dollar per demographic person spent
    for city, data in city_amounts.items():
        dollar_per_demographic[city] = {}
        for demographic_column in data.keys():
            if demographic_column != 'total_amount' and demographic_column != 'population':
                demographic_count = data[demographic_column]
                if demographic_count != 0:
                    dollar_per_demographic[city][demographic_column] = data['total_amount'] * (demographic_count / data['population'])
                else:
                    dollar_per_demographic[city][demographic_column] = None

        # Calculate per capita amount using the population from 'race|total' column
        per_capita = data['total_amount'] / data['population']
        dollar_per_demographic[city]['per_capita'] = per_capita

    return dollar_per_demographic

def extract_last_word(column_name):
    return column_name.split('|')[-1]

def plot_mean_dollar_per_demographic(dollar_per_demographic, city_census_data, demographic_columns):
    # Split dollar_per_demographic into gateway and non-gateway cities
    gateway_cities = {}
    non_gateway_cities = {}

    for city, demographics in dollar_per_demographic.items():
        is_gateway = city_census_data[city_census_data['NAME'] == city]['Gateway'].iloc[0]
        if is_gateway == 1:
            gateway_cities[city] = demographics
        else:
            non_gateway_cities[city] = demographics

    # Calculate mean dollar per demographic for gateway and non-gateway cities
    mean_dollar_per_demographic_gateway = {}
    mean_dollar_per_demographic_non_gateway = {}

    for demographic in demographic_columns:
        total_amount_gateway = sum([demographics[demographic] for city, demographics in gateway_cities.items() if pd.notna(demographics[demographic])])
        total_population_gateway = sum([city_census_data[city_census_data['NAME'] == city]['race|total'].iloc[0] for city in gateway_cities.keys()])

        total_amount_non_gateway = sum([demographics[demographic] for city, demographics in non_gateway_cities.items() if pd.notna(demographics[demographic])])
        total_population_non_gateway = sum([city_census_data[city_census_data['NAME'] == city]['race|total'].iloc[0] for city in non_gateway_cities.keys()])

        mean_dollar_per_demographic_gateway[demographic] = total_amount_gateway / total_population_gateway if total_population_gateway != 0 else 0
        mean_dollar_per_demographic_non_gateway[demographic] = total_amount_non_gateway / total_population_non_gateway if total_population_non_gateway != 0 else 0

    # Calculate expected mean dollar per person for gateway and non-gateway cities
    expected_mean_dollar_per_person_gateway = sum(mean_dollar_per_demographic_gateway.values()) / len(demographic_columns)
    expected_mean_dollar_per_person_non_gateway = sum(mean_dollar_per_demographic_non_gateway.values()) / len(demographic_columns)

    # Plot mean dollar per demographic for gateway cities
    plt.figure(figsize=(10, 6))
    for index, (demographic, value) in enumerate(mean_dollar_per_demographic_gateway.items()):
        plt.barh(extract_last_word(demographic), value, color='skyblue')
        plt.text(value, index, str(round(value, 2)), va='center')
    plt.axvline(x=expected_mean_dollar_per_person_gateway, color='red', linestyle='--', label='Expected Mean Dollar Per Person')
    plt.xlabel('Dollar Amount')
    plt.ylabel('Demographic')
    plt.title('Mean Dollar per Demographic Person Spent for Gateway Cities (Weighted by Population)')
    plt.gca().invert_yaxis()  # Invert y-axis to have the largest value at the top
    plt.legend()
    plt.show()

    # Plot mean dollar per demographic for non-gateway cities
    plt.figure(figsize=(10, 6))
    for index, (demographic, value) in enumerate(mean_dollar_per_demographic_non_gateway.items()):
        plt.barh(extract_last_word(demographic), value, color='skyblue')
        plt.text(value, index, str(round(value, 2)), va='center')
    plt.axvline(x=expected_mean_dollar_per_person_non_gateway, color='red', linestyle='--', label='Expected Mean Dollar Per Person')
    plt.xlabel('Dollar Amount')
    plt.ylabel('Demographic')
    plt.title('Mean Dollar per Demographic Person Spent for Non-Gateway Cities (Weighted by Population)')
    plt.gca().invert_yaxis()  # Invert y-axis to have the largest value at the top
    plt.legend()
    plt.show()

    # Save mean dollar per demographic data to a DataFrame
    demographic_data = pd.DataFrame(mean_dollar_per_demographic_gateway.items(), columns=['Demographic', 'Mean_Dollar_Per_Demographic_Gateway'])
    demographic_data['Mean_Dollar_Per_Demographic_Non_Gateway'] = mean_dollar_per_demographic_non_gateway.values()
    demographic_data['Expected_Mean_Dollar_Per_Person_Gateway'] = expected_mean_dollar_per_person_gateway
    demographic_data['Expected_Mean_Dollar_Per_Person_Non_Gateway'] = expected_mean_dollar_per_person_non_gateway

    # Add city-wise data for gateway cities
    for city, demographics in gateway_cities.items():
        city_data = {'City': city}
        for demographic, value in demographics.items():
            if demographic != 'per_capita':
                city_data[demographic + '_gateway'] = value
        demographic_data = demographic_data.append(city_data, ignore_index=True)

    # Add city-wise data for non-gateway cities
    for city, demographics in non_gateway_cities.items():
        city_data = {'City': city}
        for demographic, value in demographics.items():
            if demographic != 'per_capita':
                city_data[demographic + '_non_gateway'] = value
        demographic_data = demographic_data.append(city_data, ignore_index=True)

    # Save DataFrame to CSV
    demographic_data.to_csv("/Users/duartealbuquerque/Desktop/city_demographics_pc_dp.csv", index=False)

# Map projects to cities and sum amounts
city_amounts = map_projects_to_cities(project_data, city_census_data)

# Calculate dollar per demographic person spent
dollar_per_demographic = calculate_dollar_per_demographic(city_amounts)

# Plot mean dollar per demographic person spent for gateway and non-gateway cities and save data
plot_mean_dollar_per_demographic(dollar_per_demographic, city_census_data, demographic_columns)
