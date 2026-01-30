# Word Length vs Number Average


word = input("Enter a word: ")
length = len(word)
numbers = []
total = 0

for i in range(length):
    num = int(input(f"Enter number {i + 1}: "))
    numbers.append(num)
    total += num

def compute_average(num_list):
    return sum(num_list) / len(num_list)


def compare(length, avg):
    if length > avg:
        return "The word length is GREATER than the average of the numbers."
    elif length < avg:
        return "The word length is LESS than the average of the numbers."
    else:
        return "The word length is EQUAL to the average of the numbers."


average = compute_average(numbers)
result = compare(length, average)

print("\nRESULTS")
print("List of numbers entered:", numbers)
print("Length of the word:", length)
print("Average of the numbers:", average)
print(result)
