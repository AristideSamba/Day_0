import sys
def main():
    arguments = sys.argv[1:]
    nested_morse = {" ": "/ ",
                    "A": ".- ",
                    "B": "-...",
                    "C": "-.-.",
                    "D": "-..",
                    "E": ".",
                    "F": "..-.",
                    "G": "--.",
                    "H": "....",
                    "I": "..",
                    "J": ".---",
                    "K": "-.-",
                    "L": ".-..",
                    "M": "--",
                    "N": "-.",
                    "O": "---",
                    "P": ".--.",
                    "Q": "--.-",
                    "R": ".-.",
                    "S": "...",
                    "T": "-",
                    "U": "..-",
                    "V": "...-",
                    "W": ".--",
                    "X": "-..-",
                    "Y": "-.--",
                    "Z": "--..",
                    "1": ".----",
                    "2": "..---",
                    "3": "...--",
                    "4": "....-",
                    "5": ".....",
                    "6": "-....",
                    "7": "--...",
                    "8": "---..",
                    "9": "----.",
                    "0": "-----",}
    if len(arguments) == 1 and all(c.upper() in nested_morse for c in arguments[0]):
        texte = arguments[0]

        for lettre_texte in texte:
            for lettre, code in nested_morse.items():
                if lettre_texte.upper() == lettre:
                    print(code.strip(), end="")
    else:
        print("AssertionError: the arguments are bad")

if __name__ == "__main__" :
    main()