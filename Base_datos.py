class Base_Datos:
    def __init__(self):
        # Lista de empleados
        self.db_empleado_lista = []

    # Agrega un solo empleado al final de la lista
    def agregar_empleado(self, obj_empleado):
        self.db_empleado_lista.append(obj_empleado)
        return True

    # Agrega varios empleados a la vez
    def guardar_varios_empleados(self, varios_obj):
        self.db_empleado_lista.extend(varios_obj)

    # Inserta un empleado en una posición específica
    def insertar_empleados(self, indice, obj_empleado):
        self.db_empleado_lista.insert(indice, obj_empleado)

    # Imprime la información de todos los empleados
    def imprimir_info(self):
        for empleado in self.db_empleado_lista:
            print(empleado.ver_info_empleado())
