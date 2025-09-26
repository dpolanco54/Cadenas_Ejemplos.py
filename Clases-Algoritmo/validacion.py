def validarNombre(nombre):
    if nombre =="":
        return False, "El nombre es obligatorio"
    if len(nombre) < 4 or len(nombre) > 50 :
        return False, "El nombre debe de tener 4 y 50 caracteres"
    
    return True, ""

def validarCorreo(correo):
    if correo == "" :
        return False, "El correo es obligatorio"
     if len(correo) < 10 or len(correo) > 100 :
        return False, "El nombre debe de tener 10 y 100 caracteres"
    if not "@" in correo:
        return False, "El correo no contiene arroba (@)"
    return True, ""

