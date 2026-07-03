#sum of all numbers 

def find_sum(numbers):
    total = 0

    for num in numbers:
        total += num

    print("Sum =", total)

# Example
find_sum([10, 20, 30, 40, 50])

# print Each Character of a String on a New Line
text = input("Enter a string: ")

for ch in text:
    print(ch)


# even numbers in the list
numbers = [12, 15, 18, 21, 24, 27, 30]

print("Even numbers are:")

for num in numbers:
    if num % 2 == 0:
        print(num)

#function to Print the Length of Each Word
def word_length(words):
    for word in words:
        print(word, "=", len(word))

# Example
word_length(["Python", "HTML", "CSS", "Java"])

#calculate the Average of Numbers in a List
numbers = [10, 20, 30, 40, 50]

total = 0

for num in numbers:
    total += num

average = total / len(numbers)

print("Average =", average)
