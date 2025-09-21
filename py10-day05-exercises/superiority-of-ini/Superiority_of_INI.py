#!/usr/bin/python3
import re

# Uzupełnij poniższą funkcję.
def parse(s):
  lines = s.splitlines() #divide input into separate lines
  sections = [] #list for collecting sections
  current_section_data = None #key-value pairs for given section

  for line in lines:
    #Ignoring empty lines and comment lines starts with ;
    if not line or line.startswith(';'):
      continue
    #Check lines that are beginning of a new section
    if line.startswith('[') and line.endswith(']'):
      section_name = line[1:-1].strip() #clean the name of section
      current_section_data = [] #key-value pairs
      sections.append([section_name, current_section_data]) #add section and k-v empty list to sections list
    elif current_section_data is not None:
      if "=" in line:
        key, value = line.split("=",1)
        current_section_data.append([key.strip(),value.strip()])

  return sections

# -----------------------------------------------------------------------------
# Wszystko poniżej tego miejsca możesz zostawić bez zmian.
# Ale możesz na to patrzeć! Wręcz zachęcam :)

# Kod testujący.

INI1 = """
; Comment
[Section1]
Key1 = Value1
; Some empty lines below.



"""
INI1_EXPECTED = [
  ['Section1', [
    ['Key1', 'Value1'],
  ]]
]

INI2 = """
[Section1]
Key1 = Value1
Key2=Value2
   Key3    =        Value 3

[   Section2        ]
Key1=  Value1
  ; This is a comment.

"""
INI2_EXPECTED = [
  ['Section1', [
    ['Key1', 'Value1'],
    ['Key2', 'Value2'],
    ['Key3', 'Value 3'],
  ]],
  ['Section2', [
    ['Key1', 'Value1'],
  ]],
]

INI3 = """
[EmptySection]
"""
INI3_EXPECTED = [
  ['EmptySection', []],
]


INI4 = """
; Literally nothing.
"""
INI4_EXPECTED = []

INI5 = """
[SystemConfig]
load_driver = sndcard.drv
load_driver = hid.drv
load_driver = irda.drv

[SndCard]
compatibility = Sound Blaster
port = 220
irq = 7
dma = 1

[HID]
mode = USB
version = 1.0

[IRDA]
freq = 115200
"""

INI6 = """
; Light theme.
[LightTheme]
background = #FFFFFF
foreground = #000000

; Dark theme.
[DarkTheme]
background = #000000
foreground = #FFFFFF
"""

INI7 = r"""
[php]
register_globals = off
track_errors = yes
include_path = .:/usr/local/lib/php
include_path = .;c:\php\lib
"""

from pprint import pprint
func = parse
final_results = []
for args, expected_result in [
  ((INI1,), INI1_EXPECTED),
  ((INI2,), INI2_EXPECTED),
  ((INI3,), INI3_EXPECTED),
  ((INI4,), INI4_EXPECTED),
  ((INI5,), None),
  ((INI6,), None),
  ((INI7,), None),
]:
  print(f"------------------------------- Testing:")
  print(args[0])
  print("")
  actual_result = func(*args)
  final_results.append(actual_result)
  print("---Actual result:")
  pprint(actual_result)
  if expected_result is not None:
    if actual_result == expected_result:
      print("--- Result: GOOD!")
    else:
      print("---Result: WRONG!")
      print("---Expected result:")
      pprint(expected_result)
  else:
    print(f"--- Result was accumulated.")
  print()

# Kod rozszyfrowujący flagę... jeśli wszystkie testy przeszły :)
import json
import hashlib
tmp = json.dumps(final_results)
hash = hashlib.sha512(tmp.encode()).digest()

GOOD_HASH = "82e6c854a0eb66334242499de293f5445c58f7cf"
ENC_FLAG = ("4e574afd4cf87d632969827003ca74013da14bb8cd76"
            "1a1cf166a996ff9aa07e75435f1595cf9ba3424184a4")

if hash[:20].hex() == GOOD_HASH:
  print("Congratz! Here's the flag:")
  flag = bytes([f ^ h for f, h in zip(b''.fromhex(ENC_FLAG), hash[20:])])
  print(flag.decode().strip())
else:
  print("One or more results were wrong!")
