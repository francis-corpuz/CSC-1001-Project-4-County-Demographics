import sys
from build_data import get_data
from hw3 import filter_by_state, population_total, education_greater_than, education_less_than, population_by_ethnicity, population_below_poverty_level, population_by_education, percent_below_poverty_level, percent_by_education, percent_by_ethnicity

print(sys.argv)

# input list (personal checklist)
# bachelors_gt_60.ops - DONE
# ca.ops - DONE
# display_readable.ops - DONE
# filter_state.ops - DONE
# high_school_lt_60.ops - DONE
# percent_fields.ops - DONE
# pop_field.ops - DONE
# pop.ops - DONE
# some_errors.ops - DONE


def parse_input(operation: str):
    splitted = operation.strip().split(":")
    new = []
    for split_operation in splitted:
        new.append(split_operation.strip())
    return new


def main() -> None:
    if len(sys.argv) != 2:
        raise ValueError("Amount of arguments should be two!")

    loaded_data = get_data()

    try:
        with open(sys.argv[1], "r", encoding="utf-8") as operation:
            list_operations = []
            for component in operation:
                list_operations.append(component.strip().split(":"))

                    
    except:
        raise FileNotFoundError("Invalid file name!")

    for component in list_operations:
        behavior = component[0]
        try:
            if behavior == "display" and len(component) == 1:
                for county in loaded_data:
                    print("County:", county.county, "\nState:", county.state, "\n2014 Population:", county.population["2014 Population"], "Per Capita Income:", county.income["Per Capita Income"], "\n")
            
            elif behavior == "filter-state" and len(component) == 2:
                state_filter = component[1]
                loaded_data = filter_by_state(loaded_data, state_filter)
                print("Filter: state == ", state_filter, "("+str(len(loaded_data))+" N entries)")

            elif behavior == "population-total" and len(component) == 1:
                print("2014 population:", population_total(loaded_data))

            elif behavior == "filter-gt" and len(component) == 3:
                specific = component[1]
                value = float(component[2])
                specific_education = specific.split(".")
                if specific_education[0] == "Education":
                    loaded_data = education_greater_than(loaded_data, specific_education[1], value)
                print("Filter:", specific, "gt", value, "(", str(len(loaded_data)), "entries)\n")

            elif behavior == "filter-lt" and len(component) == 3:
                    specific = component[1]
                    value = float(component[2])
                    specific_education = specific.split(".")
                    if specific_education[0] == "Education":
                        loaded_data = education_less_than(loaded_data, specific_education[1], value)
                    print("Filter:", specific, "lt", value, "(", str(len(loaded_data)), "entries)\n")

            elif behavior == "population" and len(component) == 2:
                specific_two = component[1]
                list_specific_two = specific_two.split(".")
                left = list_specific_two[0]
                right = list_specific_two[1]

                if left == "Education":
                    total = population_by_education(loaded_data, right)
                elif left == "Ethnicities":
                    total = population_by_ethnicity(loaded_data, right)
                elif left == "Income" and right == "Persons Below Poverty Level":
                    total = population_below_poverty_level(loaded_data)
                print("2014", specific_two, "population:", total, "\n")

            elif behavior == "percent" and len(component) == 2:
                specific_three = component[1]
                list_specific_three = specific_three.split(".")
                left = list_specific_three[0]
                right = list_specific_three[1]

                if left == "Ethnicities":
                    total = percent_by_ethnicity(loaded_data, right)
                elif left == "Education":
                    total = percent_by_education(loaded_data, right)
                elif left == "Income" and right == "Persons Below Poverty Level":
                    total = percent_below_poverty_level(loaded_data)

                print("2014", specific_three, "percentage:", total, "\n")
            else:
                print("Error")
        except:
            print("Error")

if __name__ == "__main__":
    main()