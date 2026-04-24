class NodoBinario:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None



#Se crea el arbol binario simple

raíz = NodoBinario (44)
raíz.izquierdo = NodoBinario(23)
raíz.derecho = NodoBinario(50)
raíz.izquierdo.izquierdo = NodoBinario (19)
raíz.izquierdo.derecho= NodoBinario (24)
raíz.derecho.derecho = NodoBinario (56)
raíz.derecho.izquierdo = NodoBinario (48)
raíz.izquierdo.izquierdo.izquierdo = NodoBinario (15)
raíz.izquierdo.izquierdo.derecho = NodoBinario (20)

def inorder(nodo):
    if nodo:
        inorder(nodo.izquierdo)
        print(nodo.valor, end=" ")
        inorder(nodo.derecho)

    
def postorden(nodo):
    if nodo:
        postorden(nodo.izquierdo)
        postorden(nodo.derecho)
        print (nodo.valor, end=" ")


def preorden(nodo):
    if nodo:
        print (nodo.valor, end= " ")
        preorden(nodo.izquierdo)
        preorden(nodo.derecho)


def contarnodos(nodo):
    if not nodo:
        return 0    
    return (1 + contarnodos(nodo.izquierdo) + contarnodos(nodo.derecho))




print("Raíz: ", raíz.valor)
print("Hijo izquierdo: ", raíz.izquierdo.valor)
print("Hijo derecho: ", raíz.derecho.valor)
print ("\n\n Recorrido inorder: \n")
inorder(raíz)
print ("\n\n Recorrido postorder: \n")
postorden(raíz)
print ("\n\n Recorrido preorden: \n")
preorden(raíz)
print ("\n Total de nodos: ", contarnodos(raíz))


