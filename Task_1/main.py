def caching_fibonacci():

    # Dictionary for storing already calculated Fibonacci numbers
    cache = {}

    def fibonacci(n):

        # Base case:
        # if n is 0 or 1, return n
        if n <= 1:
            return n

        # Return value from cache if it was already calculated
        if n in cache:
            return cache[n]

        # Calculate Fibonacci number recursively
        # and save the result to cache
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)

        # Return calculated value
        return cache[n]

    # Return inner function
    return fibonacci


# Create Fibonacci function with caching
fib = caching_fibonacci()

# Test function
print(fib(5))
print(fib(10))
print(fib(15))