#!/usr/bin/python3
import re

# Uzupełnij poniższą funkcję.
def parse(s):
    s = s.split(':')
    header = s[0]
    list_add = []

    y = s[1].split(';')

    for element in y:
        q = element.strip(': ')
        q = q.split('=')
        list_add.append(q)

    return (header,list_add)

# -----------------------------------------------------------------------------
# Wszystko poniżej tego miejsca możesz zostawić bez zmian.
# Ale możesz na to patrzeć! Wręcz zachęcam :)

# Kod testujący.
func = parse
final_results = []
for args, expected_result in [
  (('Header: key=value',),                 # Test
   ('Header', [['key', 'value']])),        # Expected result

  (('Header: key1=value1; key2=value2; key3=value3',),
   ('Header', [['key1', 'value1'], ['key2', 'value2'], ['key3', 'value3']])),

  (('X-Theme: bg=#ffffff; fg=#000000',),
   ('X-Theme', [['bg', '#ffffff'], ['fg', '#000000']])),

  (('X-Encoding-Settings: charset=utf-8',),
   None),  # Main test, no expected result disclosed.

  (('X-Encoding-Settings: charset=utf-8; encoding=base64',),
   None),  # Main test, no expected result disclosed.

  (('X-Language: en=0.5; pl=0.3; de=0.2',),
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

GOOD_HASH = "38db2d1dc58e50aebcc4c9bbc8b86f50c357311c"
ENC_FLAG = ("940431019773d688dc5daf5ff7c6d25227d7f7b9e665"
            "f7ff206c4017dfba4eb13184df050559a6a26c6e228e")

if hash[:20].hex() == GOOD_HASH:
  print("Congratz! Here's the flag:")
  flag = bytes([f ^ h for f, h in zip(b''.fromhex(ENC_FLAG), hash[20:])])
  print(flag.decode().strip())
else:
  print("One or more results were wrong!")

