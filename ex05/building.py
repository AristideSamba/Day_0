import sys

def main():
  arguments = sys.argv[1:]

  if len(arguments) > 1:
      print("AssertionError: more than one argument is provided.")
      sys.exit(1)
  if len(arguments) == 1:
      arguments = arguments[0]
  else:
      arguments = input("Veuillez entrez un text: ")

  upper_chars = 0
  lower_chars = 0
  punc_chars = 0
  digits = 0
  space = 0
  total = 0

  for x in arguments:
      total += 1
      if x.isupper():
          upper_chars += 1
      elif x.islower():
          lower_chars += 1
      elif x == "." or x =="," or x == "!" or x =="?":
          punc_chars += 1
      elif x.isdigit():
          digits += 1
      elif x.isspace():
          space += 1
  print(f"The text contains {total} characters:")
  print(f"{upper_chars} upper letters")
  print(f"{lower_chars} lower letters")
  print(f"{punc_chars} punctuation marks")
  print(f"{space} spaces")
  print(f"{digits} digits")

if __name__ == "__main__":
    main()