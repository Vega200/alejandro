#numero lista 
def agregar_numero(lista, numero):
    lista.append(numero)
    return lista


mi_lista = [1, 2, 3]
print("Nueva lista:", agregar_numero(mi_lista, 4))