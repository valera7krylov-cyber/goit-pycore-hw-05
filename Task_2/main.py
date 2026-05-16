import re


def generator_numbers(text: str):

    # Find all floating point numbers in text
    numbers = re.findall(r"\d+\.\d+", text)

    # Convert found numbers to float
    # and return them one by one
    for number in numbers:

        yield float(number)


def sum_profit(text, generator_numbers):

    # Calculate total sum of numbers from generator
    return sum(generator_numbers(text))


# Test text
text = "income 1000.01 plus 27.45 and 324.00"

# Calculate total profit
total = sum_profit(text, generator_numbers)

# Print result
print(total)