# Contraseña
contraseña_correcta = "Ayudanosematematicas"


while True:
    contraseña = input("Ingresa la contraseña: ")
    
    if contraseña == contraseña_correcta:
        print("Contraseña correcta.")
        break  
    else:
        print("Contraseña incorrecta. Intenta de nuevo.")
