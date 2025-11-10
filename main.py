# ArithmeticException (division by zero)
try:
    num = 10 / 0
    print("Division result:", num)
except ZeroDivisionError:
    print("ArithmeticException: You tried to divide a number by zero!")

# NullPointerException (using None)
try:
    x = None
    print(x.upper())
except AttributeError:
    print("NullPointerException: You tried to use a variable that is None!")


# NumberFormatException (wrong string to number)
try:
    n = int("abc")
    print("Converted number:", n)
except ValueError:
    print("NumberFormatException: Cannot convert this string to a number!")


# ArrayIndexOutOfBoundsException (invalid index)
try:
    arr = [1, 2, 3]
    print(arr[5])
except IndexError:
    print("ArrayIndexOutOfBoundsException: You tried to access an invalid index!")

else:
    print("No errors happened! Everything ran successfully.")

finally:
    print("This block always runs, no matter what (error or no error).")