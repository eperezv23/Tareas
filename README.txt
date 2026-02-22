MANUAL DE USUARIO IMPLEMENTACIÓN DE LISTA DOBLEMENTE ENLAZADA EN PYTHON
CON GRAPHVIZ

Autor: Esdras Pérez

------------------------------------------------------------------------

1.  INTRODUCCIÓN

En este proyecto desarrollé una aplicación en Python que implementa una
Lista Doblemente Enlazada, permitiendo insertar, eliminar y visualizar
nodos mediante una interfaz de línea de comandos (CLI).

Cada nodo contiene: - Nombre - Apellido - Carnet - Enlace al nodo
anterior (prev) - Enlace al nodo siguiente (next)

Además, el programa genera automáticamente una representación gráfica de
la lista utilizando Graphviz, guardando cada operación como imagen en
formato PNG.

------------------------------------------------------------------------

2.  REQUISITOS DEL SISTEMA

Se requiere:

-   Python 3.10 o superior
-   Librería graphviz instalada con: pip install graphviz
-   Programa Graphviz instalado en el sistema (dot.exe)

Verificación: dot -V

------------------------------------------------------------------------

3.  EJECUCIÓN DEL PROGRAMA

Desde la carpeta donde se encuentra el archivo:

python TAREA1.py

Aparecerá el siguiente menú:

1)  Insertar al principio
2)  Insertar al final
3)  Eliminar por carnet
4)  Mostrar lista
5)  Salir

------------------------------------------------------------------------

4.  FUNCIONALIDADES

INSERTAR AL PRINCIPIO Permite agregar un nuevo nodo al inicio de la
lista. El sistema solicita nombre, apellido y carnet. Se actualizan los
punteros prev y next. Se genera automáticamente una imagen PNG.

INSERTAR AL FINAL Agrega un nodo al final de la lista. Se actualiza el
puntero tail. Se genera una imagen de la estructura actual.

ELIMINAR POR CARNET Busca el carnet dentro de la lista. Si lo
encuentra: - Ajusta correctamente los enlaces. - Genera una nueva imagen
actualizada. Si no existe, muestra advertencia.

MOSTRAR LISTA Imprime la lista en formato:

None <-> Nodo1 <-> Nodo2 <-> Nodo3 <-> None

SALIR Finaliza la ejecución del programa.

------------------------------------------------------------------------

5.  GENERACIÓN DE IMÁGENES

Después de cada inserción o eliminación, se genera automáticamente un
archivo PNG con nombre como:

lista_001_insertar_principio.png lista_002_insertar_final.png
lista_003_eliminar.png

Las imágenes muestran: - Nodo head - Nodo tail - Enlaces next - Enlaces
prev - Referencias a None

------------------------------------------------------------------------

6.  CONCLUSIÓN

El sistema demuestra el funcionamiento práctico de una lista doblemente
enlazada en Python, combinando:

-   Estructuras dinámicas de datos
-   Programación orientada a objetos
-   Interfaz CLI
-   Visualización gráfica automática

La implementación cumple con los requisitos solicitados y permite una
comprensión lógica y visual de la estructura de datos.
