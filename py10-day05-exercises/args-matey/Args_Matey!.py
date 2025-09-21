#!/usr/bin/python3
import re

# Uzupełnij poniższą funkcję.
def parse(s):
    args = [] #final arg
    current_arg = [] #working list for current args

    #State definition
    LOOKING_FOR_ARG = 'looking for arg'
    SIMPLE_ARG = 'simple arg'
    QUOTED_ARG = 'quoted arg'
    ESCAPE = 'escape'

    #start state
    state = LOOKING_FOR_ARG

    for char in s:
        if state == LOOKING_FOR_ARG:
            if char.isspace(): #ignore spaces
                continue
            elif char == '"': #begin of quoted argument
                state = QUOTED_ARG
            else: #begin of normal argument
                current_arg.append(char)
                state = SIMPLE_ARG

        elif state == SIMPLE_ARG:
            if char.isspace(): #end of normal argument + save it
                args.append("".join(current_arg))
                current_arg = []
                state = LOOKING_FOR_ARG
            else: #continue building an argument
                current_arg.append(char)

        elif state == QUOTED_ARG:
            if char == "\\": #escape sequence
                state = ESCAPE
            elif char == '"': #end of quoted argument
                args.append("".join(current_arg))
                current_arg = []
                state = LOOKING_FOR_ARG
            else: #continue building quoted argument
                current_arg.append(char)

        elif state == ESCAPE:
            if char == 'n':
                current_arg.append("\n")
            elif char == 't':
                current_arg.append("\t")
            elif char == '"':
                current_arg.append('"')
            elif char == '\\':
                current_arg.append('\\')
            else:
                return False #incorrect escape sequence
            state = QUOTED_ARG

    #End of data entry - scenarios based on the state where we end up in
    if state == LOOKING_FOR_ARG:
        return args #clear finish
    elif state == SIMPLE_ARG:
        args.append("".join(current_arg))
        return args
    elif state == QUOTED_ARG:
        return False #error - quote not closed
    elif state == ESCAPE:
        return False #error - end of data in escape sequence

    return False

# -----------------------------------------------------------------------------
# Wszystko poniżej tego miejsca możesz zostawić bez zmian.
# Ale możesz na to patrzeć! Wręcz zachęcam :)

# Kod testujący.

# UWAGA: Patrząc na testy pamiętaj o różnicy między r-string r'' a normalnym
# stringiem '' (w tym pierwszym nie działają sekwencje ucieczki typu \n).

func = parse
final_results = []
for args, expected_result in [
  (('Very Simple Test',),                # Test
   ['Very', 'Simple', 'Test']),          # Expected result

  (('"Hello, world!"',),
   ['Hello, world!']),

  (('"Hello, \\"world\\"!"',),
   ['Hello, "world"!']),

  (('Arg1 "This is argument two" Arg3',),
   ['Arg1', 'This is argument two', 'Arg3']),

  (('   Arg1     Arg2          Arg3    ',),
   ['Arg1', 'Arg2', 'Arg3']),

  ((r'"\n\t\"\\"',),
   ['\n\t"\\']),  # Escaped quotes.

  (('"Ending too soon',),
   False),

  (('"Ending too soon\\',),
   False),

  ((r'-c -v "--comment=Report generator\nVersion: 1.17" --output=report.odt',),
   None),  # Main test, no expected result disclosed.

  ((r'"--error-handling=return-false',),
   None),  # Main test, no expected result disclosed.

  ((r'-AkvV  "seek:17:write:10:A" "--input=file template.bin" "--output=file rendered.bin"',),
   None),  # Main test, no expected result disclosed.
]:
  actual_result = func(*args)
  final_results.append(actual_result)
  if expected_result is not None:
    print(f"Testing {args}: ", end="")
    if actual_result == expected_result:
      print("GOOD!")
    else:
      print(f"Wrong! Expected result: {expected_result}, "
            f"Actual result: {actual_result}")
  else:
    print(f"Running main test {args}...")

# Kod rozszyfrowujący flagę... jeśli wszystkie testy przeszły :)
import json
import hashlib
tmp = json.dumps(final_results)
hash = hashlib.sha512(tmp.encode()).digest()

GOOD_HASH = "84f4244827ef3a381bfe30c83b56b3dbce30c07a"
ENC_FLAG = ("cb552bedaa6992501fc81425ae0de62ef612e0207265"
            "5604863d297aefec8aa70c6bd3aaf9b908777f6b96b5")

if hash[:20].hex() == GOOD_HASH:
  print("Congratz! Here's the flag:")
  flag = bytes([f ^ h for f, h in zip(b''.fromhex(ENC_FLAG), hash[20:])])
  print(flag.decode().strip())
else:
  print("One or more results were wrong!")
