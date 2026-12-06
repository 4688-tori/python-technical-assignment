# Boda boda trip calculation

trip_cost = 150
number_of_trips = 3

total_cost = trip_cost * number_of_trips

print(f"Cost of one trip: KES {trip_cost}")
print(f"Number of trips: {number_of_trips}")
print(f"Total cost: KES {total_cost}")


# Sharing a bill among four friends

bill = 2350
friends = 4

# Normal division
share = bill / friends

# Floor division
whole_share = bill // friends

# Find the remainder
remainder = bill % friends

print(f"Total bill: KES {bill}")
print(f"Each person's share using /: KES {share}")
print(f"Each person's share using //: KES {whole_share}")
print(f"Remainder: KES {remainder}")

# Hotel chapati packaging

chapatis = 47
chapatis_per_bag = 6

full_bags = chapatis // chapatis_per_bag
leftover = chapatis % chapatis_per_bag

print(f"Total chapatis: {chapatis}")
print(f"Full bags: {full_bags}")
print(f"Chapatis left over: {leftover}")

# Compound interest calculation

principal = 1000
rate = 0.10
years = 3

amount = principal * (1 + rate) ** years

print(f"Initial savings: KES {principal}")
print(f"Interest rate: {rate * 100}%")
print(f"Years: {years}")
print(f"Amount after 3 years: KES {round(amount, 2)}")

# Convert minutes into hours and minutes

total_minutes = 135

hours = total_minutes // 60
minutes = total_minutes % 60

print(f"Total duration: {total_minutes} minutes")
print(f"Duration: {hours} hours and {minutes} minutes")

result1 = 10 + 4 * 2 ** 2
result2 = (10 + 4) * 2 ** 2

print(f"First expression: {result1}")
print(f"Second expression: {result2}")

# The first expression calculates the exponent first,
# followed by multiplication and addition.
# The second expression calculates what is inside
# the parentheses first, changing the final result.

# Cleaning a person's name

name = " kAMAU wanjiru "

# Count characters before cleaning
print(f"Length before cleaning: {len(name)}")

# Clean the name
clean_name = name.strip().title()

# Count characters after cleaning
print(f"Cleaned name: {clean_name}")
print(f"Length after cleaning: {len(clean_name)}")

# Working with email addresses

email = "Amina.Otieno@LuxDevHQ.com"

# Convert to lowercase
email_lower = email.lower()

# Check if email ends with .com
ends_with_com = email_lower.endswith(".com")

# Find the position of @
position = email_lower.find("@")

# Extract username
username = email_lower[:position]

print(f"Lowercase email: {email_lower}")
print(f"Ends with .com: {ends_with_com}")
print(f"Username: {username}")

# Working with sentences

sentence = "python is fun and python is powerful"

# Count occurrences
count_python = sentence.count("python")

# Replace python with Python
new_sentence = sentence.replace("python", "Python")

# Split sentence into words
words = sentence.split()

# Count the words
word_count = len(words)

print(f"Python appears: {count_python} times")
print(f"Updated sentence: {new_sentence}")
print(f"Words: {words}")
print(f"Total words: {word_count}")

# Cleaning a Kenyan phone number

phone = "0712 345 678"

# Remove spaces
clean_phone = phone.replace(" ", "")

# Check if all characters are digits
is_digit = clean_phone.isdigit()

# Convert to international format
international_phone = "+254" + clean_phone[1:]

print(f"Original phone: {phone}")
print(f"Clean phone: {clean_phone}")
print(f"Contains only digits: {is_digit}")
print(f"International format: {international_phone}")

# Joining words using hyphens

words = ["data", "engineering", "cohort", "9"]

result = "-".join(words)

print(f"Joined words: {result}")

message = "QK7H2X9 Confirmed. Ksh1,250.00 sent to JOHN KAMAU 0712345678 on 2/12/26 at 7:15 PM. New M-PESA balance is Ksh3,480.50. Transaction cost, Ksh13.00."

parts = message.split()

print(parts)
print(parts[0])

amount_text = parts[2].replace("Ksh", "").replace(",", "")
amount = float(amount_text)

print(amount)
print(type(amount))

recipient = parts[5] + " " + parts[6]
recipient_name = recipient.title()

print(recipient_name)

 # balance_text = parts[13].replace("Ksh", "").replace(",", "").rstrip(".")
 # cost_text = parts[16].replace("Ksh", "").rstrip(".")

# balance = float(balance_text)
 # cost = float(cost_text)


balance_text = parts[17].replace("Ksh", "").replace(",", "").rstrip(".")
cost_text = parts[20].replace("Ksh", "").rstrip(".")

balance = float(balance_text)
cost = float(cost_text)

print(balance)
print(cost)

balance_before = balance + amount + cost

print(f"Balance before transaction: KES {balance_before}")

cost_percentage = (cost / amount) * 100

print(round(cost_percentage, 2))

print("\n--- M-PESA TRANSACTION SUMMARY ---")
print(f"Transaction Code: {parts[0]}")
print(f"Sent to: {recipient_name}")
print(f"Amount: KES {amount:,.2f}")
print(f"Cost: KES {cost:,.2f} ({cost_percentage:.2f}%)")
print(f"Balance before: KES {balance_before:,.2f}")
print(f"Balance after: KES {balance:,.2f}")
