nombre1 = input("Nombre del primer producto:")
precio1 = float(input("Precio del primer producto."))
cantidad1 = int(input("Cantidad:"))

nombre2 = input("Nombre del segundo producto:")
precio2 = float(input("precio del segundo producto:"))
cantidad2 = int(input("Cantidad:"))

nombre3 = input("Nombre del tercer producto:")
precio3 = float(input("Precio del tercer producto:"))
cantidad3 =int(input("Cantidad:"))

subtotal1 = precio1*cantidad1
subtotal2 = precio2*cantidad2
subtotal3 = precio3*cantidad3

subtotal = subtotal1+subtotal2+subtotal3

iva = subtotal*0.16

total = subtotal+iva

print("-- TIKECT DE COMPRA --")
print(nombre1,"-",subtotal1)
print(nombre2,"-",subtotal2)
print(nombre3,"-",subtotal3)

print("Subtotal:$",round(subtotal,2))
print("IVA:$",round(iva,2))
print("Total a pagar:$",round(total,2))
