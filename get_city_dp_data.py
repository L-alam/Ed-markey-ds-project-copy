from censaurus.dataset import Decennial
from censaurus.utils.rename import SIMPLE_RENAMER

dec = Decennial(year=2020, product='dp')

# total, non-hispanic white, non-hispanic black, non-hispanic asian, hispanic
race_vars = ['DP1_0092C', 'DP1_0105C', 'DP1_0106C', 'DP1_0108C', 'DP1_0093C']
MA = dec.areas.place('Boston, MA')

city_data = dec.places(within=MA, variables=race_vars)
county_data = dec.counties(within=MA, variables=race_vars)

city_data.to_csv('ds-sen-markey-earmarks/sp24-team-b/census_data/city_census_data_dp.csv')
county_data.to_csv('ds-sen-markey-earmarks/sp24-team-b/census_data/county_census_data_dp.csv')