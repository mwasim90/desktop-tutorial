1. Print the numbers from 1 to 20 using a for loop.

for i in range(1, 20):
	print(i)

2. Print the numbers from 20 down to 1 using a for loop.
for i in range(20, 0, -1):
	print(i)

3.Print all even numbers between 1 and 50 using a for loop.
for i in range(2, 51, 2):
	print(i)

4. Print all odd numbers between 1 and 30 using a for loop.
for i in range(1, 31, 2):
	print(i)

5. Given a list of names, use a for loop to print each name on a separate line.
   Example list: ["Asha", "Ravi", "Meena", "Kiran"]

names = ["Asha", "Ravi", "Meena", "Kiran"]

for name in names:
	print(name)

6. Print the numbers from 5 to 15 using range().

for i in range(5, 16):
    print(i)

7. Print the multiples of 3 from 3 to 30 using range() with a step.
for i in range(3, 31, 3):
	print(i)

8. Ask the user for a number and print its multiplication table from 1 to 10.

num = int(input("Enter a number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)

9. Find the sum of numbers from 1 to 100 using a for loop.

total = 0

for i in range(1, 101):
	total = total + i
	print("sum:", total)

10. Count how many vowels are present in a word entered by the user.

i = "data science"
count = 0

for letter in i.lower():
	if letter in "aeious":
		count = count + 1
print("Number of vowles:", count)

11. Print the numbers from 1 to 10 using a while loop.

x = 1

while x <= 10:
	print(x)
	x = x + 1

12. Print a countdown from 10 to 1 using a while loop, then print "Time's up!".

x = 10

while x >=1:	
	print(x)
	x = x - 1
print("time is up")

13. Ask the user to enter numbers repeatedly. Stop when the user enters 0.

x = int(input("enter a number (0 to stop):"))

while x != 0:
	print("you entered", x)
	x = int(input("Enter a number (0 to stop):"))

print("stop")

14. Keep asking the user to enter a password until they enter "python123".
    Then display "Login successful!".

password = input("enter the password:")

while password != "python123":
	print("wrong password. Try again")
	password = input("enter the password:")

print("login sucessfull")

15. Print numbers from 1 to 10, but stop the loop when the number reaches 7.
    Use break.

for i in range(1, 11):
	if i == 7:
		break
	print(i)

16. Print numbers from 1 to 10, but skip 5.
    Use continue.
for i in range(1, 11):
	if i == 5:
		continue
	print(i)

17. Write a for loop that uses pass as a placeholder, then print
    "Program completed" after the loop.

for i in range(1, 6):
    pass

print("Program completed")

18. Use nested loops to display 3 rows, with 4 numbers in each row.
    Display the row number and the number within that row.

for row in range(1, 4):
    for num in range(1, 5):
        print("Row", row, "Number", num)

19. Use nested loops to print this pattern:
    *
    * *
    * * *

for row in range(1, 4):
    for star in range(row):
        print("*", end=" ")
    print()

20. Use nested loops to print this pattern:
    1
    1 2
    1 2 3
    1 2 3 4

for row in range(1, 5):
    for num in range(1, row + 1):
        print(num, end=" ")
    print()


