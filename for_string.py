text = "C#"
""" for i in text:
    print(i)
"""

#Prindi sõne tagurpidi (viimasest tähemärgist esimese juurde, iga täht sõnest kuvatakse eraldi reale tagurpidi järjekorras).

lenght = len(text)
print(lenght)

for letter in range(len(text) -1, -1, -1):
    print(text[letter]) 