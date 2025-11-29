N = 1000
decorations = [[False for _ in range(N)] for _ in range(N)]
for grid in range(887,960):
    for light in range (9,630):
        decorations[grid][light] = True
for grid in range(454,845):
    for light in range (398,449):
        decorations[grid][light] = True
for grid in range (539,560):
    for light in range (243,966):
        decorations[grid][light] = False
for grid in range (370,677):
    for light in range (819,869):
        decorations[grid][light] = False
for grid in range (145,371):
    for light in range (40,998):
        decorations[grid][light] = False
for grid in range (301,809):
    for light in range (3,454):
        decorations[grid][light] = False
for grid in range (351,952):
    for light in range (678,909):
        decorations[grid][light] = True
for grid in range (720,898):
    for light in range (196,995):
        decorations[grid][light] = not decorations[grid][light]
for grid in range (831,905):
    for light in range (394,861):
        decorations[grid][light] = not decorations[grid][light]
compteur = 0
for grid in decorations:
    for light in grid:
        if light == True:
            compteur += 1
print("il y a", compteur, "lumières allumées")