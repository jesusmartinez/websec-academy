# Read common-passwords.csv and generate payloads for password guessing attacks
import csv


with open('common-passwords.csv', 'r') as f:
    reader = csv.reader(f)
    passwords = [row[0] for row in reader if row]  # Read all non-empty rows

# Generate payloads
payloads = []
payloads.append(("wiener", "peter"))
for password in passwords:
    # Create tuple of (username, password)
    payloads.append(("carlos", password))
    # Every 3nd password, add a payload with real username and password
    if len(payloads) % 2 == 0:
        payloads.append(("wiener", "peter"))

# payloads now contains tuples of (username, password) in a csv file
with open('final3.csv', 'w') as f:
    writer = csv.writer(f)
    writer.writerows(payloads)