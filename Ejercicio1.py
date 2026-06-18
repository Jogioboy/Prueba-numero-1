#creacion de funciones 

def calcular_comision(precio_producto, tipo_producto):
    porcentaje_comision = 0
    #pasar a minuscula y quitar espacios para comparar
    #nota .lower es para pasar todo a minuscula
    tipo_producto_personalizado = tipo_producto.lower().strip()
    if tipo_producto_personalizado == "alimentos":                         
        porcentaje_comision = 0.05 
    elif tipo_producto_personalizado == "aseo":
        porcentaje_comision = 0.08
    elif tipo_producto_personalizado == "ropa":
        porcentaje_comision = 0.01
    elif tipo_producto_personalizado == "tecnologia":
        porcentaje_comision = 0.17

#funcion para pedir un numero entero correcto 
def pedir_numero_entero(mensaje_solicitud, mensaje_error):
    
        try:
            #pedimos y convertimos un numero 
            numero = int(input(mensaje_solicitud))
            #si no falla, el numero es correcto, asi que lo retornamos
            return numero
        except ValueError:
            print(mensaje_error)
#entrada : cantidad de ventas 
cantidad_ventas = pedir_numero_entero("ingrese la cantidad de ventas: ", "la cantidad de ventas debe ser un numero entero: ")
#definir el total de comision y de venta
total_comision = 0
total_ventas = 0

#proceso : preguntar datos por cada venta y preguntar comision

for i in range(cantidad_ventas):
    precio_producto = pedir_numero_entero("ingrese el precio del producto: ", "el precio debe ser un numero entero")
    tipo_producto = input("ingrese el tipo del producto: ")
    comision_producto = calcular_comision(precio_producto, tipo_producto)
    total_comision += comision_producto
    total_ventas += precio_producto
#salida : mostrar total de comision y total de venta 
print("total de ventas: $", total_ventas)
print("total de comision: $", total_comision)