from censaurus.dataset import ACS5
from censaurus.utils.rename import SIMPLE_RENAMER

acs = ACS5(year=2022)

age_vars = acs.variables.filter_by_group('B01001')
race_vars = acs.variables.filter_by_group('B03002')
language_vars = acs.variables.filter_by_group('B06007')
education_vars = acs.variables.filter_by_group('B15003')
income_vars = acs.variables.filter_by_group('B29003') + ['B06011_001E']
immigrant_vars = acs.variables.children_of('B05002_001E', include_root=True)
transportation_vars = acs.variables.children_of('B08301_001E', include_root=True)
snap_vars = acs.variables.filter_by_group('B19058')

MA = acs.areas.state('MA')

city_data = acs.places(within=MA, variables=age_vars + race_vars + language_vars + education_vars + income_vars + immigrant_vars + transportation_vars + snap_vars)
county_data = acs.counties(within=MA, variables=age_vars + race_vars + language_vars + education_vars + income_vars + immigrant_vars + transportation_vars + snap_vars)

group_prefixes = {
    'B01001': 'pop',
    'B03002': 'race',
    'B06007': 'language',
    'B15003': 'education',
    'B29003': 'poverty',
    'B05002': 'immigration',
    'B08301': 'transportation',
    'B19058': 'snap',
    'B06011': 'income'
}

SIMPLE_RENAMER.add_group_prefixes(group_prefixes)
city_data = SIMPLE_RENAMER.rename(city_data)
county_data = SIMPLE_RENAMER.rename(county_data)

city_data.to_csv('ds-sen-markey-earmarks/sp24-team-b/census_data/city_census_data.csv')
county_data.to_csv('ds-sen-markey-earmarks/sp24-team-b/census_data/county_census_data.csv')