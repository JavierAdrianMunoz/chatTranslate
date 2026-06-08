import soundcard as sc

print("Altavoces disponibles:")

for speaker in sc.all_speakers():
    print(speaker)