import datetime as dt

def decorador(func):
    def tiempo(*args, **kwargs):
        start = dt.datetime.now()
        resultado= func(*args, **kwargs)
        end = dt.datetime.now()
        print(f"tiempo demorado en ejecutar: {(end - start).seconds}")
        return resultado
    return tiempo


class Persona:
    def __init__(self):
        try:
            nombre = input("Ingrese su nombre: ")
            if type(nombre) != str:
                raise ValueError("Ingrese un string para nombre")
            edad = int(input("Ingrese su edad: "))
            if type(nombre) != str:
                raise ValueError("Ingrese un int para edad")
            self.nombre = nombre
            self.edad = edad
            self.ciudad = input("Ingrese su ciudad: ")
        except ValueError as e:
            print(e)
    @decorador
    def imprimir(self):
        print(f"{self.nombre}, {self.edad}, {self.ciudad}")

class empleado (Persona):
    def __init__(self):
        super().__init__()
        self.sueldo = 0
        self.impuesto = 0

    @decorador
    def sueldo(self):
        try:
            sueldo = float(input("Ingrese su sueldo: "))
            if type(sueldo) != float:
                raise ValueError("Ingrese un string para nombre")
        except ValueError as e:
            print(e)

    @decorador
    def impuesto(self):
        if self.sueldo > 5500:
            self.impuesto = self.sueldo*9/100
            print(f"Tiene que pagar um impuesto de {self.impuesto} soles")
        else:
            self.impuesto = 0
            print("No tiene impuesto que pagar")

    @decorador
    def manejoDiccionario(self):
        diccionario = {"nombre": self.nombre, "edad": self.edad, "sueldo": self.sueldo,
                       "impuesto": self.impuesto}
        print(f"diccionario guardado: {diccionario}")
        return diccionario



def mostrar_empleados(*args):
    lista_empleados = []
    for empleado in args:
        lista_empleados.append(empleado)
    print(lista_empleados)
    return(lista_empleados)

def encontrar_empleado(lista_empleados: list):
    nombre = input("Ingrese su nombre: ")
    for empleado in lista_empleados:
        if nombre == empleado["nombre"]:
            print(f"El empleado {empleado["nombre"]} fue encontrado")
            print(empleado)
            return empleado
    print("El empleado no existe")
    return None



Empleado_1 = empleado()
Empleado_2 = empleado()
Empleado_3 = empleado()

lista_empleados= mostrar_empleados(Empleado_1.manejoDiccionario(), Empleado_2.manejoDiccionario(), Empleado_3.manejoDiccionario())

encontrar_empleado(lista_empleados)


