#function 1: takes in the counties dataset list and returns the sum of 2014 populations for every county
def population_total(counties: list) -> int:
    population_sum = 0
    for county in counties:
        population_sum += county.population["2014 Population"]
    return population_sum

#===============================================================================================================


#function 2: takes in list of county objects and returns whose state attribute matches two-letter state abbreviation
def filter_by_state(counties: list, state: str) -> list:
    county_list = []
    for county in counties:
        if county.state == state:
            county_list.append(county)
    return county_list

#===============================================================================================================


#function 3: takes in list of county objects and returns population of the specified education dictionary key
def population_by_education(counties: list, key: str) -> float:
    population_total = 0
    for county in counties:
            population_total += (county.population["2014 Population"] * county.education[key] / 100)
    return population_total


#===============================================================================================================


# function 4: takes in list of county objects and returns population amount depending on ethnicity key
def population_by_ethnicity(counties: list, key: str) -> float:
    population_total = 0
    for county in counties:
         population_total += (county.population["2014 Population"] * county.ethnicities[key] / 100)
    return population_total


#===============================================================================================================


# function 5: takes in list of county objects and returns population amount depending on poverty level key
def population_below_poverty_level(counties: list) -> float:
    population_total = 0
    for county in counties:
        population_total += (county.population["2014 Population"] * county.income["Persons Below Poverty Level"] / 100)
    return population_total

#===============================================================================================================

# function 6: takes in list of county objects and returns overall 2014 percentage corresponding to specified education key
def percent_by_education(counties: list, key: str) -> float:
    percentage_total = 0
    for county in counties:
        percentage_total += (100 * (population_by_education(counties, key)) / county.population["2014 Population"])
    return percentage_total

#===============================================================================================================

# function 7 in list of county objects and returns overall 2014 percentage corresponding to specified ethnicity key
def percent_by_ethnicity(counties: list, key: str) -> float:
    percentage_total = 0
    for county in counties:
        percentage_total += (100 * (population_by_ethnicity(counties, key)) / county.population["2014 Population"])
    return percentage_total

#===============================================================================================================

# function 8: takes in list of county objects and return overall 2014 percentage depending on poverty level key
def percent_below_poverty_level(counties: list) -> float:
    percentage_total = 0
    for county in counties:
        percentage_total += (100 * (population_below_poverty_level(counties)) / county.population["2014 Population"])
    return percentage_total

#===============================================================================================================

# function 9: takes in list of county objects and return counties whose education[key] value is greater than or less than the given percentage threshold, respectively.
def education_greater_than(counties: list, key: str, threshold: float) -> list:
    county_list = []
    for county in counties:
        if county.education[key] > threshold:
            county_list.append(county)
    return county_list

#===============================================================================================================

# function 10: takes in list of county objects and return counties whose education[key] value is greater than or less than the given percentage threshold, respectively.
def education_less_than(counties: list, key: str, threshold: float) -> list:
    county_list = []
    for county in counties:
        if county.education[key] < threshold:
            county_list.append(county)
    return county_list

#===============================================================================================================

# function 11: takes in list of county objects and return counties whose ethnicities[key] value is greater than or less than the given percentage threshold, respectively
def ethnicity_greater_than(counties: list, key: str, threshold: float) -> list:
    county_list = []
    for county in counties:
        if county.ethnicities[key] > threshold:
            county_list.append(county)
    return county_list

#===============================================================================================================

# function 12: takes in list of county objects and return counties whose ethnicities[key] value is greater than or less than the given percentage threshold, respectively
def ethnicity_less_than(counties: list, key: str, threshold: float) -> list:
    county_list = []
    for county in counties:
        if county.ethnicities[key] > threshold:
            county_list.append(county)
    return county_list

#===============================================================================================================

# function 13: takes in list of county objects and return counties whose income["Persons Below Poverty Level"] value is greater than or less than the threshold, respectively
def below_poverty_level_greater_than(counties: list, threshold: float) -> list:
    county_list = []
    for county in counties:
        if county.income["Persons Below Poverty Level"] > threshold:
            county_list.append(county)
    return county_list

#===============================================================================================================

# function 13: takes in list of county objects and return counties whose income["Persons Below Poverty Level"] value is greater than or less than the threshold, respectively
def below_poverty_level_less_than(counties: list, threshold: float) -> list:
    county_list = []
    for county in counties:
        if county.income["Persons Below Poverty Level"] < threshold:
            county_list.append(county)
    return county_list

