import sys
from bmi_functions import calculate_bmi, get_category


def main():

	try:
		if len(sys.argv) !=3:
			print("Usage: python3 bmi_calculator.py <height> <weight>")
			return

		height = float(sys.argv[1])
		weight = float(sys.argv[2])


		bmi = calculate_bmi(weight, height)
		category = get_category(bmi)
	
		print(f"Height: {height} m")
		print(f"Weight: {weight} kg")
		print(f"BMI is: {bmi:.1f}")
		print(f"Category: {category}")


	except ValueError:
		print("Please enter numbers only.") 

if __name__ == "__main__":
	main()

