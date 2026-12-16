#Kirjuta programm, mis käib läbi iga tähe sõnes ja prindib selle välja.

text = "hello"
""" for i in text:
    print(i)
"""

#Prindi sõne tagupidi (viimasest tähemägist esimese juurde, iga täht sõnest kuvatakse erldi reale tagurpidi järjekorras ).

lenght = len(text)
ptint(lenght)

for letter in range(len(text) -1, -1, -1):
    print(text[letter])