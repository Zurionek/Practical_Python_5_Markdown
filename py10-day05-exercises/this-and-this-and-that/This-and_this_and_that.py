#!/usr/bin/python3
import re

# Uzupełnij poniższą funkcję.
def extract(s):
  pattern = r'^\d{2}:\d{2}:\d{2} ([A-Z]+) ([A-Z])(\d+) "([^"]*)"'
  is_match = re.match(pattern, s)

  if is_match:
    level = is_match.group(1)
    code_letter = is_match.group(2)
    code_num = int(is_match.group(3))
    msg = is_match.group(4)

    result = {"level": level,
              "code": (code_letter, code_num),
              "msg": msg
              }

    return result

# -----------------------------------------------------------------------------
# Wszystko poniżej tego miejsca możesz zostawić bez zmian.
# Ale możesz na to patrzeć! Wręcz zachęcam :)

# Kod testujący.
func = extract
final_results = []
for args, expected_result in [
  (('12:33:01 WARNING W715 "Funny smell detected but I have no nose."',), {
    "level": "WARNING",
    "code": ("W", 715),
    "msg": "Funny smell detected but I have no nose."
  }),
  (('00:27:17 ERROR Z1 "Something aweful has happened."',), {
    "level": "ERROR",
    "code": ("Z", 1),
    "msg": "Something aweful has happened."
  }),
  (('07:51:41 DEBUG D65 "Just a debug message."',), {
    "level": "DEBUG",
    "code": ("D", 65),
    "msg": "Just a debug message."
  }),
  (('16:38:26 DEBUG D12 "Just a debug message."',), None),
  (('03:11:53 INFO C7 "Just a debug message."',), None),
  (('11:23:25 INFO I55 "Just a debug message."',), None),
  (('22:52:29 ERROR A220 "Oh no an error."',), None),
  (('20:47:39 INFO I2025 "Regex is fun."',), None),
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

GOOD_HASH = "e38dfc0c682ca13b51e2578bfd29cb72e3992166"
ENC_FLAG = ("d7fc259802342701d194a316d460454b49225b8095a1"
            "a85b669f96200e363b1607e0738c343b84597bea8167")

if hash[:20].hex() == GOOD_HASH:
  print("Congratz! Here's the flag:")
  flag = bytes([f ^ h for f, h in zip(b''.fromhex(ENC_FLAG), hash[20:])])
  print(flag.decode().strip())
else:
  print("One or more results were wrong!")

