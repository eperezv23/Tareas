from dataclasses import dataclass
from typing import Optional

try:
    from graphviz import Digraph
    GRAPHVIZ_OK = True
except ImportError:
    GRAPHVIZ_OK = False


@dataclass
class Nodo:
    nombre: str
    apellido: str
    carnet: str
    prev: Optional["Nodo"] = None
    next: Optional["Nodo"] = None

    def etiqueta(self) -> str:
        return f"{self.nombre} {self.apellido}\\nCarnet: {self.carnet}"


class ListaDoblementeEnlazada:
    def __init__(self):
        self.head: Optional[Nodo] = None
        self.tail: Optional[Nodo] = None
        self.operacion_num = 0

    def insertar_al_principio(self, nombre: str, apellido: str, carnet: str) -> None:
        nuevo = Nodo(nombre, apellido, carnet)
        if self.head is None:
            self.head = self.tail = nuevo
        else:
            nuevo.next = self.head
            self.head.prev = nuevo
            self.head = nuevo

        self._post_operacion("insertar principio")

    def insertar_al_final(self, nombre: str, apellido: str, carnet: str) -> None:
        nuevo = Nodo(nombre, apellido, carnet)
        if self.tail is None:
            self.head = self.tail = nuevo
        else:
            nuevo.prev = self.tail
            self.tail.next = nuevo
            self.tail = nuevo

        self._post_operacion("insertar final")

    def eliminar_por_valor(self, carnet: str) -> bool:
        actual = self.head
        while actual is not None:
            if actual.carnet == carnet:
                if actual == self.head and actual == self.tail:
                    self.head = self.tail = None
                elif actual == self.head:
                    self.head = actual.next
                    if self.head:
                        self.head.prev = None
                elif actual == self.tail:
                    self.tail = actual.prev
                    if self.tail:
                        self.tail.next = None
                else:
                    actual.prev.next = actual.next
                    actual.next.prev = actual.prev

                self._post_operacion("eliminar")
                return True

            actual = actual.next
        return False

    def mostrar_lista(self) -> None:
        partes = ["None"]
        actual = self.head
        while actual is not None:
            partes.append(f"{actual.nombre} {actual.apellido} ({actual.carnet})")
            actual = actual.next
        partes.append("None")
        print(" <-> ".join(partes))

    def _post_operacion(self, accion: str) -> None:
        self.operacion_num += 1
        self.generar_grafico_png(f"lista_{self.operacion_num:03d}_{accion}")

    # ✅ OJO: ESTA FUNCIÓN VA DENTRO DE LA CLASE (con indentación)
    def generar_grafico_png(self, nombre_archivo: str) -> None:
        if not GRAPHVIZ_OK:
            return

        g = Digraph("ListaDoble", format="png")
        g.attr(rankdir="LR")

        g.node("NONE_L", "None", shape="box")
        g.node("NONE_R", "None", shape="box")

        if self.head is None:
            g.edge("NONE_L", "NONE_R", label="vacía")
            g.render(filename=nombre_archivo, cleanup=True)
            return

        # Crear nodos (mapa por id(objeto) => id string)
        idx = 0
        mapa = {}
        actual = self.head
        while actual is not None:
            nid = f"N{idx}"
            mapa[id(actual)] = nid
            g.node(nid, actual.etiqueta(), shape="record")
            idx += 1
            actual = actual.next  # ✅ CORRECTO (no next1)

        # Enlaces next/prev
        actual = self.head
        while actual is not None:
            a = mapa[id(actual)]
            if actual.next is not None:
                b = mapa[id(actual.next)]
                g.edge(a, b, label="next")
                g.edge(b, a, label="prev")
            actual = actual.next

        g.edge("NONE_L", mapa[id(self.head)], label="head")
        g.edge(mapa[id(self.tail)], "NONE_R", label="tail")

        g.render(filename=nombre_archivo, cleanup=True)


def pedir_datos() -> tuple[str, str, str]:
    nombre = input("Nombre: ").strip()
    apellido = input("Apellido: ").strip()
    carnet = input("Carnet: ").strip()
    return nombre, apellido, carnet


def menu():
    lista = ListaDoblementeEnlazada()

    while True:
        print("\n===== MENÚ LISTA DOBLEMENTE ENLAZADA =====")
        print("1) Insertar al principio")
        print("2) Insertar al final")
        print("3) Eliminar por carnet")
        print("4) Mostrar lista")
        print("5) Salir")

        op = input("Elige una opción: ").strip()

        if op == "1":
            n, a, c = pedir_datos()
            lista.insertar_al_principio(n, a, c)
            print("✅ Insertado al principio.")
        elif op == "2":
            n, a, c = pedir_datos()
            lista.insertar_al_final(n, a, c)
            print("✅ Insertado al final.")
        elif op == "3":
            c = input("Carnet a eliminar: ").strip()
            ok = lista.eliminar_por_valor(c)
            print("✅ Eliminado." if ok else "⚠️ No se encontró ese carnet.")
        elif op == "4":
            lista.mostrar_lista()
        elif op == "5":
            print("Saliendo...")
            break
        else:
            print("⚠️ Opción inválida.")


if __name__ == "__main__":
    menu()