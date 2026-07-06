needstone = ["diamond", "ruby", "emerald"]
allstone = ["cobblestone", "diamond", "gold", "iron", "asd", "platinum", "emerald"]
answer = "True"
for elem in needstone:
    if elem not in allstone:
        answer = "False"
print(answer)