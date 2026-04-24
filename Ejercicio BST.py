from collections import deque

class Tarea:
    def __init__(self, titulo, prioridad):
        self.titulo    = titulo
        self.prioridad = int(prioridad)   # 1-100
        self.estado    = "pendiente"

    def __str__(self):
        return f"[{self.prioridad:>3}] {self.titulo} ({self.estado})"

class NodoBST:
    def __init__(self, tarea):
        self.tarea     = tarea
        self.izquierdo = None
        self.derecho   = None

class BST:
    def __init__(self):
        self.raiz = None

    def insertar(self, tarea):
        if self.raiz is None:
            self.raiz = NodoBST(tarea)
        else:
            self.insertar_recursivo(self.raiz, tarea)
        
    #Se compara para mantener el orden
    def insertar_recursivo(self, nodo, tarea):
        if tarea.prioridad < nodo.tarea.prioridad:
            if nodo.izquierdo is None:
                nodo.izquierdo = NodoBST (tarea)
            else:
                self.insertar_recursivo(nodo.izquierdo, tarea)

        else:
            if nodo.derecho is None:
                nodo.derecho = NodoBST (tarea)
            else:
                self.insertar_recursivo(nodo.derecho, tarea)

    def buscar (self, prioridad):
        return self.buscar_recursivo(self.raiz, prioridad)
    
    def buscar_recursivo (self, nodo, prioridad):
        if nodo is None:
            return False
        if nodo.tarea.prioridad == prioridad:
            return nodo.tarea
        if prioridad < nodo.tarea.prioridad:
            return self.buscar_recursivo(nodo.izquierdo, prioridad)
        else:
            return self.buscar_recursivo(nodo.derecho, prioridad)
        

    def eliminar (self, prioridad):
        self.raiz = self.eliminar_recursivo (self.raiz, int(prioridad))

    def eliminar_recursivo(self, nodo, prioridad):
        if nodo is None:
            return None
        
        if prioridad < nodo.tarea.prioridad:
            nodo.izquierdo = self.eliminar_recursivo (nodo.izquierdo, prioridad)
        elif prioridad > nodo.tarea.prioridad:
            nodo.derecho = self.eliminar_recursivo (nodo.derecho, prioridad)
        else:
            if nodo.izquierdo is None and nodo.derecho is None:
                return None
            
            if nodo.izquierdo is None:
                return nodo.derecho
            if nodo.derecho is None:
                return nodo.izquierdo
            
            sucesor = self.encontrar_minimo(nodo.derecho)
            nodo.tarea = sucesor.tarea
            nodo.derecho = self.eliminar_recursivo(nodo.derecho, sucesor.tarea.prioridad)

        return nodo
    def encontrar_minimo (self, nodo):
        while nodo.izquierdo is not None:
            nodo = nodo.izquierdo
        return nodo
    
    def mayorprioridad(self):
        if self.raiz is None:
            return None
        nodo = self.raiz
        while nodo.derecho:
            nodo = nodo.derecho
        return nodo.tarea
    
    def inorder(self):
        resultado = []
        self.inorder_recursivo(self.raiz, resultado)
        return resultado

    def inorder_recursivo(self, nodo, lista): 
        if nodo:
            self.inorder_recursivo(nodo.izquierdo, lista)
            lista.append(nodo.tarea)
            self.inorder_recursivo(nodo.derecho, lista)

#SISTEMA DE GESTIÓN

class SistemaGestion:
    def __init__(self):
        self.cola = deque()
        self.pila = []
        self.bst = BST ()

    def agregar (self, titulo, prioridad):
        tarea = Tarea(titulo, prioridad)
        self.cola.append(tarea)
        self.bst.insertar(tarea)
        self.pila.append(("agregar", tarea))
        print (f"Tarea agregada: {tarea}")

    def procesarsiguiente(self):
        if not self.cola:
            print("Cola vacía, no hay pendientes")
            return
        tarea = self.cola.popleft()
        tarea.estado = "completada"
        self.bst.eliminar(tarea.prioridad)
        self.pila.append(("procesar", tarea))
        print (f"Procesada: {tarea}")

    def deshacer (self):
        if not self.pila:
            print("No hay nada para deshacer")
            return
        accion, tarea = self.pila.pop()
        if accion == "agregar":
            #Quitar de la cola y BST
            if tarea in self.cola:
                self.cola.remove(tarea)
            self.bst.eliminar(tarea.prioridad)
            print(f"Deshecho agregar: {tarea.titulo}")
        elif accion == "procesar":
            #volver a poner como pendiente
            tarea.estado = "pendiente"
            self.cola.appendleft(tarea)
            self.bst.insertar(tarea)
            print(f"Deshecho procesar: {tarea.titulo} vuelve a la cola")


    def buscar (self, prioridad):
        tarea = self.bst.buscar(int(prioridad))
        if tarea:
            print(f"Encontrada: {tarea}")
        else:
            print(f"No existe tarea con priordad {prioridad}")

    def mostrartodas(self):
        tareas = self.bst.inorder()
        if not tareas:
            print("No hay tareas en el BST")
            return
        print("Tareas de menor a mayor prioridad: ")
        for t in tareas:
            print(f" {t}")
        mayor = self.bst.mayorprioridad()
        print(f"\n Mayor prioridad: {mayor}")

# Menu interactivo
def menu():
    sg = SistemaGestion()
    opciones = """
╔══════════════════════════════════════╗
║     SISTEMA DE GESTIÓN DE TAREAS     ║
╠══════════════════════════════════════╣
║  1. Agregar tarea                    ║
║  2. Procesar siguiente (cola)        ║
║  3. Deshacer última acción (pila)    ║
║  4. Buscar tarea por prioridad (BST) ║
║  5. Mostrar todas por prioridad      ║
║  6. Salir                            ║
╚══════════════════════════════════════╝"""
    while True:
        print(opciones)
        opc = input ("Opcion: ").strip()

        if opc == "1":
            titulo = input(" Titulo de la tarea: ").strip()
            prioridad = input(" Prioridad de 1 a 100 ").strip()

            if not prioridad.isdigit() or not (1<= int(prioridad) <= 100):
                print ("Debe ser un numero entre 1 y 100 ")
            else:
                sg.agregar(titulo,prioridad)

        elif opc == "2":
            sg.procesarsiguiente()

        elif opc == "3":
            sg.deshacer()

        elif opc == "4":
            prioridad = input(" Prioridad a buscar: ").strip()
            if prioridad.isdigit():
                sg.buscar(prioridad)
            else:
                print("Ingrese un valor válido")

        elif opc == "5":
            sg.mostrartodas()

        elif opc == "6":
            print ("Hasta luego!")
            break

        else:
            print("Opcion invalida")
menu()


