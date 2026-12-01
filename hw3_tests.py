import data
import build_data
import unittest
import hw3
from hw3 import population_total, filter_by_state, population_by_education, population_by_ethnicity, population_below_poverty_level, percent_by_education, percent_by_ethnicity, percent_below_poverty_level, education_greater_than, education_less_than, ethnicity_greater_than, ethnicity_less_than, below_poverty_level_greater_than, below_poverty_level_less_than

# These two values are defined to support testing below. The
# data within these structures should not be modified. Doing
# so will affect later tests.
#
# The data is defined here for visibility purposes in the context
# of this course.
full_data = build_data.get_data()

reduced_data = [
    data.CountyDemographics(
        {'Percent 65 and Older': 13.8,
         'Percent Under 18 Years': 25.2,
         'Percent Under 5 Years': 6.0},
        'Autauga County',
        {"Bachelor's Degree or Higher": 20.9,
         'High School or Higher': 85.6},
        {'American Indian and Alaska Native Alone': 0.5,
         'Asian Alone': 1.1,
         'Black Alone': 18.7,
         'Hispanic or Latino': 2.7,
         'Native Hawaiian and Other Pacific Islander Alone': 0.1,
         'Two or More Races': 1.8,
         'White Alone': 77.9,
         'White Alone, not Hispanic or Latino': 75.6},
        {'Per Capita Income': 24571,
         'Persons Below Poverty Level': 12.1,
         'Median Household Income': 53682},
        {'2010 Population': 54571,
         '2014 Population': 55395,
         'Population Percent Change': 1.5,
         'Population per Square Mile': 91.8},
        'AL'),
    data.CountyDemographics(
        {'Percent 65 and Older': 15.3,
         'Percent Under 18 Years': 25.1,
         'Percent Under 5 Years': 6.0},
        'Crawford County',
        {"Bachelor's Degree or Higher": 14.3,
         'High School or Higher': 82.2},
        {'American Indian and Alaska Native Alone': 2.5,
         'Asian Alone': 1.6,
         'Black Alone': 1.6,
         'Hispanic or Latino': 6.7,
         'Native Hawaiian and Other Pacific Islander Alone': 0.1,
         'Two or More Races': 2.8,
         'White Alone': 91.5,
         'White Alone, not Hispanic or Latino': 85.6},
        {'Per Capita Income': 19477,
         'Persons Below Poverty Level': 20.2,
         'Median Household Income': 39479},
        {'2010 Population': 61948,
         '2014 Population': 61697,
         'Population Percent Change': -0.4,
         'Population per Square Mile': 104.4},
        'AR'),
    data.CountyDemographics(
        {'Percent 65 and Older': 17.5,
         'Percent Under 18 Years': 18.1,
         'Percent Under 5 Years': 4.8},
        'San Luis Obispo County',
        {"Bachelor's Degree or Higher": 31.5,
         'High School or Higher': 89.6},
        {'American Indian and Alaska Native Alone': 1.4,
         'Asian Alone': 3.8,
         'Black Alone': 2.2,
         'Hispanic or Latino': 22.0,
         'Native Hawaiian and Other Pacific Islander Alone': 0.2,
         'Two or More Races': 3.4,
         'White Alone': 89.0,
         'White Alone, not Hispanic or Latino': 69.5},
        {'Per Capita Income': 29954,
         'Persons Below Poverty Level': 14.3,
         'Median Household Income': 58697},
        {'2010 Population': 269637,
         '2014 Population': 279083,
         'Population Percent Change': 3.5,
         'Population per Square Mile': 81.7},
        'CA'),
    data.CountyDemographics(
        {'Percent 65 and Older': 11.5,
         'Percent Under 18 Years': 21.7,
         'Percent Under 5 Years': 5.8},
        'Yolo County',
        {"Bachelor's Degree or Higher": 37.9,
         'High School or Higher': 84.3},
        {'American Indian and Alaska Native Alone': 1.8,
         'Asian Alone': 13.8,
         'Black Alone': 3.0,
         'Hispanic or Latino': 31.5,
         'Native Hawaiian and Other Pacific Islander Alone': 0.6,
         'Two or More Races': 5.0,
         'White Alone': 75.9,
         'White Alone, not Hispanic or Latino': 48.3},
        {'Per Capita Income': 27730,
         'Persons Below Poverty Level': 19.1,
         'Median Household Income': 55918},
        {'2010 Population': 200849,
         '2014 Population': 207590,
         'Population Percent Change': 3.4,
         'Population per Square Mile': 197.9},
        'CA'),
    data.CountyDemographics(
        {'Percent 65 and Older': 19.6,
         'Percent Under 18 Years': 25.6,
         'Percent Under 5 Years': 4.9},
        'Butte County',
        {"Bachelor's Degree or Higher": 17.9,
         'High School or Higher': 89.2},
        {'American Indian and Alaska Native Alone': 1.0,
         'Asian Alone': 0.3,
         'Black Alone': 0.2,
         'Hispanic or Latino': 5.8,
         'Native Hawaiian and Other Pacific Islander Alone': 0.2,
         'Two or More Races': 2.3,
         'White Alone': 96.1,
         'White Alone, not Hispanic or Latino': 90.6},
        {'Per Capita Income': 20995,
         'Persons Below Poverty Level': 15.7,
         'Median Household Income': 41131},
        {'2010 Population': 2891,
         '2014 Population': 2622,
         'Population Percent Change': -9.4,
         'Population per Square Mile': 1.3},
        'ID'),
    data.CountyDemographics(
        {'Percent 65 and Older': 15.3,
         'Percent Under 18 Years': 25.1,
         'Percent Under 5 Years': 6.9},
        'Pettis County',
        {"Bachelor's Degree or Higher": 15.2,
         'High School or Higher': 81.8},
        {'American Indian and Alaska Native Alone': 0.7,
         'Asian Alone': 0.7,
         'Black Alone': 3.4,
         'Hispanic or Latino': 8.3,
         'Native Hawaiian and Other Pacific Islander Alone': 0.3,
         'Two or More Races': 1.9,
         'White Alone': 92.9,
         'White Alone, not Hispanic or Latino': 85.5},
        {'Per Capita Income': 19709,
         'Persons Below Poverty Level': 18.4,
         'Median Household Income': 38580},
        {'2010 Population': 42201,
         '2014 Population': 42225,
         'Population Percent Change': 0.1,
         'Population per Square Mile': 61.9},
        'MO'),
    data.CountyDemographics(
        {'Percent 65 and Older': 18.1,
         'Percent Under 18 Years': 21.6,
         'Percent Under 5 Years': 6.5},
        'Weston County',
        {"Bachelor's Degree or Higher": 17.2,
         'High School or Higher': 90.2},
        {'American Indian and Alaska Native Alone': 1.7,
         'Asian Alone': 0.4,
         'Black Alone': 0.7,
         'Hispanic or Latino': 4.2,
         'Native Hawaiian and Other Pacific Islander Alone': 0.0,
         'Two or More Races': 2.2,
         'White Alone': 95.0,
         'White Alone, not Hispanic or Latino': 91.5},
        {'Per Capita Income': 28764,
         'Persons Below Poverty Level': 11.2,
         'Median Household Income': 55461},
        {'2010 Population': 7208,
         '2014 Population': 7201,
         'Population Percent Change': -0.1,
         'Population per Square Mile': 3.0},
        'WY')
    ]

slo_data = [data.CountyDemographics(
        {'Percent 65 and Older': 17.5,
         'Percent Under 18 Years': 18.1,
         'Percent Under 5 Years': 4.8},
        'San Luis Obispo County',
        {"Bachelor's Degree or Higher": 31.5,
         'High School or Higher': 89.6},
        {'American Indian and Alaska Native Alone': 1.4,
         'Asian Alone': 3.8,
         'Black Alone': 2.2,
         'Hispanic or Latino': 22.0,
         'Native Hawaiian and Other Pacific Islander Alone': 0.2,
         'Two or More Races': 3.4,
         'White Alone': 89.0,
         'White Alone, not Hispanic or Latino': 69.5},
        {'Per Capita Income': 29954,
         'Persons Below Poverty Level': 14.3,
         'Median Household Income': 58697},
        {'2010 Population': 269637,
         '2014 Population': 279083,
         'Population Percent Change': 3.5,
         'Population per Square Mile': 81.7},
        'CA')]

class TestCases(unittest.TestCase):
    pass

    # Part 1

    # test population_total

    def test_population_total(self): #test population total of all counties
        self.assertEqual(318857056, population_total(full_data))

    def test_population_empty(self): #test population of empty list
        self.assertEqual(0, population_total([]))


#===============================================================================================================


    # Part 2

    # test filter_by_state

    def test_california(self): #filters by counties in California
        self.assertEqual(2, len(filter_by_state(reduced_data, "CA"))) #a list of 2 county objects should return 

    def test_california_full(self): #filters by all counties in California in the full dataset
        self.assertEqual(58,len(filter_by_state(full_data, "CA")))


#===============================================================================================================


    # Part 3

    # test population_by_education

    def test_slo(self): #by slo county
        self.assertEqual(87911.145, population_by_education(slo_data, "Bachelor's Degree or Higher"))

    def test_empty(self): #empty list
        self.assertEqual(0, population_by_education([], "Bachelor's Degree or Higher"))

#---------------------------------------------------------------------------------------------------------------


    # test population_by_ethnicity

    def test_slo_ethnicities(self): #slo 2014 population by asian ethnicity
        self.assertEqual(10605, int(population_by_ethnicity(slo_data, "Asian Alone")))

    def test_empty_ethnicity_list(self): #empty list
        self.assertEqual(0, population_by_ethnicity([], "Asian Alone"))


#---------------------------------------------------------------------------------------------------------------


    # test population_below_poverty_level

    def test_slo_below_poverty(self): #slo population below poverty level
        self.assertEqual(39908, int(population_below_poverty_level(slo_data)))

    def test_empty_below(self): # empty list
        self.assertEqual(0, population_below_poverty_level([]))


#===============================================================================================================


    # Part 4

    # test percent_by_education

    def test_slo_education_percentages(self): #slo percentage of bacehlors degree or higher
        self.assertEqual(31.5, percent_by_education(slo_data, "Bachelor's Degree or Higher"))

    def test_empty_education_percentages(self): #empty list
        self.assertEqual(0, percent_by_education([], "Bachelor's Degree or Higher"))

#---------------------------------------------------------------------------------------------------------------

    # test percent_by_ethnicity

    def test_slo_ethnicity_percentages(self): #percentage of slo by asian alone ethnicity
        self.assertEqual(3, int(percent_by_ethnicity(slo_data, "Asian Alone")))

    def test_empty_ethnicity_percentages(self): #empty list
        self.assertEqual(0, percent_by_ethnicity([], "Asian Alone"))

#---------------------------------------------------------------------------------------------------------------

    # test percent_below_poverty_level

    def test_slo_below_poverty_level(self): #percentage of slo by below poverty level
        self.assertEqual(14, int(percent_below_poverty_level(slo_data)))

    def test_empty_below_poverty(self): #percentage of slo by below poverty level
            self.assertEqual(0, int(percent_below_poverty_level([])))

#===============================================================================================================

    # Part 5

    # test education_greater_than

    def test_education_greater_reduced(self): #reduced data set filtered by bachelors percentage greater than %30
        self.assertEqual(2, len(education_greater_than(reduced_data, "Bachelor's Degree or Higher", 30)))

    def test_empty_greater(self): #empty list
        self.assertEqual([], education_greater_than([], "Bachelor's Degree or Higher", 10))

#---------------------------------------------------------------------------------------------------------------

    # test education_less_than

    def test_education_less_than(self): #reduced data set filtered by bachelors percentage less than 30%
        self.assertEqual(5, len(education_less_than(reduced_data, "Bachelor's Degree or Higher", 30)))

    def test_empty_less_than(self): #empty list
        self.assertEqual([], education_less_than([], "Bachelor's Degree or Higher", 10))

#---------------------------------------------------------------------------------------------------------------

    # test ethnicity_greater_than

    def test_ethnicity_greater_than(self): #reduced data set filtered by white alone greater 90%
        self.assertEqual(4, len(ethnicity_greater_than(reduced_data, "White Alone", 90)))

    def test_empty_ethnicity_greater_than(self): #empty list
        self.assertEqual(0, len(ethnicity_greater_than([], "White Alone", 90)))

#---------------------------------------------------------------------------------------------------------------

    # test ethnicity_less_than

    def test_ethnicity_less_than(self): #reducded data set filtered by white alone lower than 90%
        self.assertEqual(4, len(ethnicity_less_than(reduced_data, "White Alone", 90)))

    def test_empty_ethnicity_less_than(self): #empty list
        self.assertEqual(0, len(ethnicity_less_than([], "White Alone", 90)))

#---------------------------------------------------------------------------------------------------------------

    # test below_poverty_level_greater_than

    def test_below_poverty_greater(self): #reduced data set filtered by persons above poverty level than 15%
        self.assertEqual(4, len(below_poverty_level_greater_than(reduced_data, 15)))

    def test_below_poverty_greater_empty(self): # empty list
            self.assertEqual(0, len(below_poverty_level_greater_than([], 15)))

#---------------------------------------------------------------------------------------------------------------

    # test below_poverty_level_less_than

    def test_below_poverty_less(self): #reduced data set filtered by persons above poverty below than 15%
        self.assertEqual(3, len(below_poverty_level_less_than(reduced_data, 15)))

    def test_below_poverty_less_empty(self): # empty list
        self.assertEqual(0, len(below_poverty_level_less_than([], 15)))

def test_population_total_empty(self):
    self.assertEqual(hw3.population_total([]), 0)



if __name__ == '__main__':
    unittest.main()

