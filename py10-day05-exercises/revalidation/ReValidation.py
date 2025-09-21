#!/usr/bin/python3
import re

# Uzupełnij poniższą funkcję.
def validate(s):
  return bool(re.fullmatch(r'^([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9] [A-Z]+ [A-Z]\d{1,4} "[^"]*"$',s))


# -----------------------------------------------------------------------------
# Wszystko poniżej tego miejsca możesz zostawić bez zmian.
# Ale możesz na to patrzeć! Wręcz zachęcam :)

# Kod testujący.
func = validate
final_results = []
for args, expected_result in [
  (('12:33:01 WARNING W715 "Funny smell detected but I have no nose."',), True),
  (('00:27:17 ERROR Z1 "Something aweful has happened."',), True),
  (('17:52:49 INFO I2412 "User changed clock from 24h to 12h."',), True),
  (('This is totally wrong',), False),
  (('00;27;17 ERROR E2 "Wait, where is the error?"',), False),
  (('99:99:99 ERROR E999 "Timestamp is not valid in this entry."',), False),
  (('1x:-::1"1 X-Y-Z ???? So"Many"Things"Wrong"Here',), False),
  (('07:51:41 DEBUG D65 "Just a debug message."',), None),
  (('21|23|25 debug X123 "Just a debug message."',), None),
  (('04:41:12 DEBUG 555 "Just a debug message."',), None),
  (('16:38:26 DEBUG D12 "Just a debug message."',), None),
  (('23:28:01 INFO C1?3 "Just a debug message."',), None),
  (('03:11:53 INFO C7 "Just a debug message."',), None),
  (('11:23:25 INFO I55 "Just a debug message."',), None),
  (('19:55:37 ERROR A219 Oh no an error.',), None),
  (('22:52:29 ERROR A220 "Oh no an error."',), None),
  (('01:91:03 ERROR A230 "Oh no an error."',), None),
  (('01:11:03 X123 "Just a debug message."',), None),
  (('01:11:03 ERROR "Just a debug message."',), None),
  (('01:11:03 ERROR X123',), None),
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

GOOD_HASH = "d0005f495c306f7e84551a4c74b82775185ede67"
ENC_FLAG = ("f17e7089182a1dc151b90cdbdc8e143a3ad85329ba90"
            "09f7d51e70f48c37ef063050a036f5aeacfab80f0d65")

if hash[:20].hex() == GOOD_HASH:
  print("Congratz! Here's the flag:")
  flag = bytes([f ^ h for f, h in zip(b''.fromhex(ENC_FLAG), hash[20:])])
  print(flag.decode().strip())
else:
  print("One or more results were wrong!")

