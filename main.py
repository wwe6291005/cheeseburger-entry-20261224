import os
entry = "Steam-toast a soft bun; smash 45g salted beef thin till crisp-edged, flip, melt American cheese; add 2 pickles, diced onion, ketchup, mustard; wrap 30s."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(entry)
print(entry)
