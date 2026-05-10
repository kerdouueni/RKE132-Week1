#Kirjutada programm, mis küsib kasutajanime ja tervitab teda nimepidi.

#Algus
#Küsi kasutajalt eesnimi
#Salvesta väärtus muutujasse first_name
#Väljastab tervitust: "Hello, <eesnimi>!"
#Lõpp

first_name = input("Enter your first name:")
print("Hello, " + first_name + "!")

#f-string 
print(f"Hello, {first_name}!")

#Tehke nii, et programm küsiks kasutajalt mitte ainult eesnime, vaid perekonnanime ning tervitaks teda nime ja perekonnanimega.

last_name = input("enter your last name:")
print(f"Hello, {first_name} {last_name}!")