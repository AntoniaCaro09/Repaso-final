
# ------------ Códigos validadores -----------

def validar_codigo(codigo, productos):
    if codigo.strip() == "":
        return False
    if codigo.upper() in productos:
        return False
    return True


def validar_nombre(nombre):
    return nombre.strip() != ""


def validar_categoria(categoria):
    return categoria.strip() != ""


def validar_precio(precio):
    try:
        precio = int(precio)
        return precio > 0
    except:
        return False


def validar_disponible(opcion):
    return opcion.lower() in ("s", "n")


def validar_stock(stock):
    try:
        stock = int(stock)
        return stock >= 0
    except:
        return False


def validar_vendidos(vendidos):
    try:
        vendidos = int(vendidos)
        return vendidos >= 0
    except:
        return False

#-.-------- Buscar código --------------

def buscar_codigo(codigo, productos):
    codigo = codigo.upper()

    for c in productos:
        if c.upper() == codigo:
            return True

    return False


#----------- Actualizar precio --------------------

def actualizar_precio(codigo, nuevo_precio, productos):

    codigo = codigo.upper()

    for c in productos:
        if c.upper() == codigo:
            productos[c][2] = nuevo_precio
            return True

    return False
