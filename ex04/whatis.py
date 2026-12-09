import sys


def odd_even():
    arguments = sys.argv[1:]

    if len(arguments) == 0:
        sys.exit(0)
    elif len(arguments) > 1:
        print("AssertionError: more than one argument is provided")
        sys.exit(1)
        
    try:
        argument = int(arguments[0])
    except ValueError:
        print("AssertionError: argument is not an integer")
        sys.exit(1)

    if argument % 2 == 0:
        print("I'm Even.")
    else:
        print("I'm Odd.")

odd_even()

