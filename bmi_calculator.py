def calculate_bmi(weight, height):
    return weight / (height ** 2)


def classify_bmi(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal weight"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


def get_positive_number(prompt):
    while True:
        try:
            value = float(input(prompt))

            if value <= 0:
                print("Error: Enter a number greater than zero.")
                continue

            return value

        except ValueError:
            print("Error: Please enter a valid number.")


def bmi_calculator():
    print("=" * 45)
    print("         OASIS BMI CALCULATOR")
    print("=" * 45)

    while True:
        print("\nEnter your details:")

        weight = get_positive_number("Enter weight (kg): ")
        height = get_positive_number("Enter height (m): ")

        bmi = calculate_bmi(weight, height)
        category = classify_bmi(bmi)

        print("\n" + "=" * 45)
        print("              BMI RESULTS")
        print("=" * 45)

        print(f"Weight: {weight:.2f} kg")
        print(f"Height: {height:.2f} m")
        print(f"BMI: {bmi:.2f}")
        print(f"Category: {category}")

        print("=" * 45)

        again = input("\nCalculate again? (y/n): ").strip().lower()

        if again != "y":
            print("\nThank you for using Oasis BMI Calculator!")
            break


if __name__ == "__main__":
    bmi_calculator()
