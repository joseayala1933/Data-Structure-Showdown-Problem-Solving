# Pick one question from timed_challenge.txt
# Paste the question as a comment below
# Set a timer for 30 minutes and complete the question!
#3. Remove Duplicates (Keep Order)
#Return the values in the order they first appeared, without duplicates.
#Input: ["apple", "banana", "apple", "kiwi", "banana"]
#Output: ["apple", "banana", "kiwi"]

def remove_duplicates_keep_order(values):
    seen = set()
    result = []
    for v in values:
        if v not in seen:
            seen.add(v)
            result.append(v)
    return result
while True:
    user_input = input("Enter items separated by spaces (or type 'exit' to quit): ")
    if user_input.lower() == "exit":
        print("Thank You, Bye!")
        break

    items = user_input.split()
    print("Without duplicates:", remove_duplicates_keep_order(items))

#for this exercise, I selected the “Remove Duplicates (Keep Order)” problem. I decided to use a combination of a list and a set because they balance the need for order with the need for detect duplicates. The list keeps the original order, while the set allows for quick O(1) relation checks to ensure no value is added more than once. This approach gave me both correctness and efficiency without making the code too complex.

#the 30minute time limit pushed me toward a straightforward rather than complex solution. I could have considered more advanced approaches, such as using an OrderedDict or list comprehensions with conditionals, but those may have bugs if rushed. Instead, I chose the simplest method I could think of correctly on the first try: iterating through the input, checking each element against a set, and appending only the first occurrence to the result list.

#the main trade-off I made under time pressure was sacrificing absolute minimal code length in favor of clarity and maintainability, which is not necessraily a bad thing. The loop-based method is slightly longer than a one-liner solution, but it is easy to read and verify quickly. Under timed conditions, ensuring that my solution worked for edge cases—like empty input or all duplicates—was more important than squeezing the code into fewer lines.
    

