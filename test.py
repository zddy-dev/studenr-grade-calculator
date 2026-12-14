nom = input('Ecris ton nom: ')
age = int(input('Ecris ton age: '))
first_note = float(input('Renseigne ta premiere note: '))
second_note = float(input('Renseigne ta seconde note: '))
third_note = float(input('Renseigne ta derniere note: '))
moyenne = (first_note+second_note+third_note)/3
print(f'Nom: {nom}')
print(f'Age: {age}')
print(f'Premiere note: {first_note}')
print(f'Deuxieme note: {second_note}')
print(f'Troisieme note: {third_note}')
if first_note > 20 or first_note < 0 or second_note > 20 or second_note < 0 or third_note > 20 or third_note < 0:
    print('Erreur')
else:
    print(f'Moyenne: {moyenne:.2f}')
    if moyenne < 10:
        print('Ajourné')
    if moyenne < 12 :
        print('Passable')
    if moyenne < 14:
        print('Assez bien')
    if moyenne < 16:
        print('Bien')
    if moyenne >= 16:
        print('Tres bien')