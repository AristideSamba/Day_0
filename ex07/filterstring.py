import sys

def main():
    arguments = sys.argv[1:]

    if len(arguments) == 2 and arguments[1].isdigit():
        texte = arguments[0]
        nombre = int(arguments[1])

        est_plus_long = lambda mot: len(mot)> nombre
        mots= [mot for mot in texte.split() if est_plus_long(mot)]
        print(mots)
    else:
        print("AssertionError: the arguments are bad")

if __name__ == "__main__":
    main()
