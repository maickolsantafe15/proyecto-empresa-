
from Empleado_modelo import Empleado_modelo
from Base_datos import Base_Datos
from Empleado_modelo    import Empleado_modelo
from diccionario  import datos_diccionario


# creo la base de datos de empleados
obj_bd_Empleado_lista = Base_Datos()
# creo el objeto empleado que voy a agregar
obj_empleado = Empleado_modelo("chogaht", "Perez", "123456789", "987654321")
obj_empleado2 = Empleado_modelo("seraphin", "Gomez", "987654321", "123456789")
obj_empleado3= Empleado_modelo("yasuo", "gustavo", "404040404", "505050505")


# llamo el metodo de la base de datos que guarda al objeto
#creo una lista para guardar masivamente

lista_nuevos_modelos = [obj_empleado, obj_empleado2]

obj_bd_Empleado_lista.agregar_empleado(obj_empleado) # guardar un obj

# insertar un empleado en una posición específica
obj_bd_Empleado_lista.insertar_empleados(1, obj_empleado3)

#Imprimo toda la lista de empleados
obj_bd_Empleado_lista.imprimir_info()



obj_diccionario= datos_diccionario()
info= obj_diccionario.sacar_valores()
print(info)


nuevo_diccionario = {
    "1092533266": {
        "nombre": "Brayan",
        "apellido": "Coronado",
        "maquinas": ("maquina2", "maquina3")
    }
}



obj_diccionario.actualizar_info(nuevo_diccionario)
obj_diccionario.imprimir_info()