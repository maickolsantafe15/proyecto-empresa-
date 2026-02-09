class datos_diccionario:

    def __init__(self):
        self.datos_diccionario = {
            "1092533266": {
                "nombre": "Maickol",
                "apellido": "Santafe",
                "maquinas": ("maquina2", "maquina3")
            }
        }

    def longitud_diccionario(self):
        return len(self.datos_diccionario)

    def limpiar_diccionario(self):
        self.datos_diccionario.clear()

    def copiar_diccionario(self):
        return self.datos_diccionario.copy()

    def sacar_elementos(self):
        return self.datos_diccionario.items()

    def devolver_llaves(self):
        return self.datos_diccionario.keys()

    def sacar_valores(self):
        return self.datos_diccionario.values()

    def eliminar_elemento(self, clave):
        return self.datos_diccionario.pop(clave)

    def eliminar_elementos(self):
        return self.datos_diccionario.popitem()

    def actualizar_info(self, nuevo_diccionario):
        self.datos_diccionario.update(nuevo_diccionario)

    def imprimir_info(self):
        for clave, valor in self.datos_diccionario.items():
            print(f"{clave} -> {valor}")






