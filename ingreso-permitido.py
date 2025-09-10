# Paso 1: Solicitar que ingrese la edad del cliente
    
edad = int(input("Por favor ingrese su edad: "))


# Paso 2: Verificar si la edad ingresada cumple con el requisito parra ingresar a la discoteca

permitido = True if edad >= 18 else False

# Paso 3: Mostrar al usuario si su cliente puede o no ingresar a la discoteca

if permitido:
    print("Puede ingresar a la discoteca")
else:
    print("No se puede ingresar siendo menor de edad")
