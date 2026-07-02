# Big Program: Odd/Even Analyzer with Arrays

def main():
    print("Welcome to the Odd/Even Analyzer!")
    
    # Step 1: Take user input as an array
    numbers = list(map(int, input("Enter numbers separated by space: ").split()))
    
    # Step 2: Create arrays to store odd and even numbers separately
    odd_numbers = []
    even_numbers = []
    
    # Step 3: Loop through the array and classify numbers
    for num in numbers:
        if num % 2 == 0:
            even_numbers.append(num)
            print(f"{num} is Even")
        else:
            odd_numbers.append(num)
            print(f"{num} is Odd")
    
    # Step 4: Display results
    print("\nSummary:")
    print(f"Odd numbers: {odd_numbers}")
    print(f"Even numbers: {even_numbers}")
    
    # Step 5: Extra feature – count totals
    print(f"Total Odd numbers: {len(odd_numbers)}")
    print(f"Total Even numbers: {len(even_numbers)}")

if __name__ == "__main__":
    main()
