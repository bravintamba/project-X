import os
import time
import sys
from pathlib import Path

# Add current directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

import importlib.util

# Import functions from functions.library.py
spec = importlib.util.spec_from_file_location(
    "functions_library", 
    Path(__file__).parent / "functions.library.py"
)
functions_lib = importlib.util.module_from_spec(spec)
spec.loader.exec_module(functions_lib)

# extracting functions from the library
cubic_numbers = functions_lib.cubic_numbers
square_numbers = functions_lib.square_numbers
arithmetic_sequence = functions_lib.arithmetic_sequence
geometric_sequence = functions_lib.geometric_sequence
generate_primes = functions_lib.generate_primes
divisibility_sequence = functions_lib.divisibility_sequence
get_even_numbers = functions_lib.get_even_numbers
get_odd_numbers = functions_lib.get_odd_numbers
display_pattern = functions_lib.display_pattern

def clear_screen():
    # Clear the console screen based on the operating system
    if os.name == 'nt':  # For Windows
        os.system('cls')
    else:  # For Unix/Linux/Mac
        os.system('clear')

#the first paragraph (intoduction)
print("Hello! Welcome to our Mathematics program where we create different number patterns.")
time.sleep(10)  # Pause for 10 seconds to allow the user to read the introduction
clear_screen()

print("In this program, we will explore how numbers relate to each other and how we can use them to create number patterns.")
time.sleep(10)  # Pause for 10 seconds to allow the user to read the introduction
clear_screen()

print("We will look at examples of number patterns. This is a great way to understand mathematics and see how it relates to the world around us.")
time.sleep(10)  # Pause for 8 seconds to allow the user to read the introduction
clear_screen()

print("Welcome to this journey of discovering number patterns!")
time.sleep(10)  # Pause for 10 seconds to allow the user to read the introduction
clear_screen()


#listing the patterns
print("Here are some number patterns we will explore:")
time.sleep(5)  # Pause for 5 seconds to allow the user to read the
clear_screen()

print("We can create different number patterns using different formulas and rules. Here are some examples of number patterns:")
print("1. Cubic numbers pattern")
print("2. Square numbers pattern")
print("3. Arithmetic progression pattern")
print("4. Geometric progression pattern")
print("5. Prime numbers pattern")
print("6. Divisibility pattern")
print("7. Odd numbers pattern")
print("8. Even numbers pattern")



#pattern generator.............


#user input for pattern selection.
print("Would you like to explore one of these number patterns? Please choose a number from the list above.")
pattern_choice = input("Choose the pattern number you want to explore: ")

# Get the number of terms to generate
try:
    num_terms = int(input("How many terms would you like to see? "))
    if num_terms <= 0:
        print("Please enter a positive number.")
    else:
        clear_screen()
        
        if pattern_choice == "1":
            pattern = cubic_numbers(num_terms)
            display_pattern("Cubic Numbers Pattern", pattern)
        
        elif pattern_choice == "2":
            pattern = square_numbers(num_terms)
            display_pattern("Square Numbers Pattern", pattern)
        
        elif pattern_choice == "3":
            first_term = int(input("Enter the first term: "))
            common_diff = int(input("Enter the common difference: "))
            pattern = arithmetic_sequence(first_term, common_diff, num_terms)
            display_pattern(f"Arithmetic Progression (first={first_term}, diff={common_diff})", pattern)
        
        elif pattern_choice == "4":
            first_term = int(input("Enter the first term: "))
            common_ratio = int(input("Enter the common ratio: "))
            pattern = geometric_sequence(first_term, common_ratio, num_terms)
            display_pattern(f"Geometric Progression (first={first_term}, ratio={common_ratio})", pattern)
        
        elif pattern_choice == "5":
            pattern = generate_primes(num_terms)
            display_pattern("Prime Numbers Pattern", pattern)
        
        elif pattern_choice == "6":
            divisor = int(input("Enter the divisor: "))
            pattern = divisibility_sequence(divisor, num_terms)
            display_pattern(f"Divisibility Pattern (divisor={divisor})", pattern)
        
        elif pattern_choice == "7":
            pattern = get_odd_numbers(num_terms * 2)[:num_terms]
            display_pattern("Odd Numbers Pattern", pattern)
        
        elif pattern_choice == "8":
            pattern = get_even_numbers(num_terms * 2)[:num_terms]
            display_pattern("Even Numbers Pattern", pattern)
        
        else:
            print("Invalid choice. Please choose a number between 1 and 8.")

except ValueError:
    print("Please enter valid numbers.")   







