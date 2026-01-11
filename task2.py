def get_valid_input(prompt, min_val, max_val):
    """Repeatedly prompts the user for input until a valid number is provided."""
    while True:
        try:
            value = float(input(prompt))
            if min_val <= value <= max_val:
                return value
            else:
                print(f"Error: Please enter a value between {min_val} and {max_val}.")
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

def calculate_bmi(weight, height):
    """Calculates BMI using the formula: weight / (height^2)"""
    return weight / (height ** 2)

def classify_bmi(bmi):
    """Classifies the BMI into standard health categories."""
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 24.9:
        return "Normal weight"
    elif 25.0 <= bmi < 29.9:
        return "Overweight"
    else:
        return "Obese"

def main():
    print("--- Pro BMI Calculator ---")
    
    # Get user input with validation
    # Weight range: 10kg to 500kg | Height range: 0.5m to 3.0m
    weight = get_valid_input("Enter your weight in kg: ", 10.0, 500.0)
    height = get_valid_input("Enter your height in meters: ", 0.5, 3.0)
    
    # Process
    bmi = calculate_bmi(weight, height)
    category = classify_bmi(bmi)
    
    # Output
    print("-" * 25)
    print(f"Your BMI is: {bmi:.2f}")
    print(f"Category:    {category}")
    print("-" * 25)

if __name__ == "__main__":
    main()