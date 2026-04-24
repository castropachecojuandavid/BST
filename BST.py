class NodoBST:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None

class BST:
    def __init__(self):
        self.raíz = None

    def insertar (self, valor):
        if self.raíz is None:
            self.raíz = NodoBST(valor)
        else:
            self.insertar_recursivo(self.raíz, valor)
        
    #Se compara para mantener el orden
    def insertar_recursivo(self, nodo, valor):
        if valor < nodo.valor:
            if nodo.izquierdo is None:
                nodo.izquierdo = NodoBST (valor)
            else:
                self.insertar_recursivo(nodo.izquierdo, valor)

        else:
            if nodo.derecho is None:
                nodo.derecho = NodoBST (valor)
            else:
                self.insertar_recursivo(nodo.derecho, valor)

    def buscar (self, valor):
        return self.buscar_recursivo(self.raíz, valor)
    
    def buscar_recursivo (self, nodo, valor):
        if nodo is None:
            return False
        if nodo.valor == valor:
            return True
        if valor < nodo.valor:
            return self.buscar_recursivo(nodo.izquierdo, valor)
        else:
            return self.buscar_recursivo(nodo.derecho, valor)
        
def inorder(self):
    self.inorder_recursivo(self.raíz)
    print()

def inorder_recursivo(self, nodo):
    if nodo:
        self.inorder_recursivo(nodo.izquierdo)
        print(nodo.valor, end=" ")
        self.inorder_recursivo(nodo.derecho)

def eliminar (self, valor):
    self.raíz = self.eliminar_recursivo (self.raíz, valor)

def eliminar_recursivo(self, nodo, valor):
    if nodo is None:
        return None
    
    if valor < nodo.valor:
        nodo.izquierdo = self.eliminar_recursivo (nodo.izquierdo, valor)
    elif valor > nodo.valor:
        nodo.derecho = self.eliminar_recursivo (nodo.derecho, valor)
    else:
        if nodo.izquierdo is None and nodo.derecho is None:
            return None
        
        if nodo.izquierdo is None:
            return nodo.derecho
        if nodo.derecho is None:
            return nodo.izquierdo
        
        sucesor = self.encontrar_minimo(nodo.derecho)
        nodo.valor = sucesor.valor
        nodo.derecho = self.eliminar_recursivo(nodo.derecho, sucesor.valor)

    return nodo
def encontrar_minimo (self, nodo):
    while nodo.izquierdo is not None:
        nodo = nodo.izquierdo
    return nodo