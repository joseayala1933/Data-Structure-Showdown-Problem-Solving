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

    

