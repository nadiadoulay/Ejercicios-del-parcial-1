from super_heroes_data import superheroes

def buscarHeroe (lista,pos):
    if pos>=len(lista):
        print("Capitan America no esta en la lista")
        return
    if lista[pos]["name"]=="Captain America":
        print("Capitan America esta en la lista")
        return
    buscarHeroe(lista,pos+1)
buscarHeroe(superheroes,0)

def listarHeroes (lista,pos):
    if pos>=len(lista):
        return
    print (lista[pos]["name"])
    listarHeroes(lista,pos+1)
listarHeroes(superheroes,0)
