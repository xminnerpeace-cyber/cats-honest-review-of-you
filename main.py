# One Line Only: Your Cat's Honest Review of You
line = "He calls himself my owner; I call him the can opener with a mortgage."
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)
# End of entry — cat review in /output/entry.txt, 120 chars or fewer
