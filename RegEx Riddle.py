import re
FLAG = "HexA{ITISLIKEAcrosswordPUZZLEbutDIFFERENT}" # <---- o tutaj

#RegEx 1: HexA{jeden lub wiecej znakow ktore nie sa nawiasami klamrowymi}
assert re.match(r"^HexA{[^{}]+}$", FLAG), "First test failed"

#RegEx 2: 36 liter malych lub wielkich
assert re.match(r"^.*{[A-Za-z]{36}}$", FLAG), "Second test failed"

#RegEx 3: itislikea - bez wzgledu na wielkosc znakow
assert re.match(
r"^.*{[Ii][Tt][Ii][Ss][Ll][Ii][Kk][Ee][Aa].*}$", FLAG), "Third test failed"

#RegEx 4: 9 wielkich liter, 9 małych, 6 wielkich, słowo but, 9 wielkich
assert re.match(r"^.*{[A-Z]{9}[a-z]{9}[A-Z]{6}but[A-Z]{9}}$", FLAG), "Fourth test failed"

#RegEx 5: słowo PUZZLE + 12 małych lub wielkich liter
assert re.match(r".*PUZZLE[A-Za-z]{12}}$", FLAG), "Fifth test failed"

#RegEx 6: 9 liter małych lub wielkich + słowo crossword + 18 dowolnych liter
assert re.match(
r".*[A-Za-z]{9}[cC][rR][oO][sS][sS][wW][oO][rR][dD][A-Za-z]{18}}$",
FLAG), "Sixth test failed"

#RegEx 7: DIFFERENT (litera F jeden lub wiecej razy)
assert re.match(r".*DI[F]+ERENT}$", FLAG), "Seventh test failed"
print("Well done! You've found the flag!", FLAG)

#HexA{ITISLIKEAcrosswordPUZZLEbutDIFFERENT}