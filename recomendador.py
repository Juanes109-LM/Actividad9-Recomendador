usuarios_historial = {
    "Ana": [5, 2, 1, 4],
    "Luis": [1, 5, 2, 1],
    "Marta": [2, 1, 5, 2],
    "Juan": [4, 2, 1, 5],
    "Sara": [1, 3, 2, 1],
    "Invitado": [0, 0, 0, 0] 
}


productos_datos = {
    "celular": {
        "nombre": "Celular",
        "recomendado": "Audífonos",
        "img_compra": "imagenes/celular.jpeg",
        "img_rec": "imagenes/audifonos.jpg"
    },
    "portatil": {
        "nombre": "Portátil",
        "recomendado": "Mouse",
        "img_compra": "imagenes/portatil.webp",
        "img_rec": "imagenes/mouse.webp"
    },
    "tv": {
        "nombre": "Televisor",
        "recomendado": "Barra de sonido",
        "img_compra": "imagenes/tv.webp",
        "img_rec": "imagenes/barra.webp"
    },
    "consola": {
        "nombre": "Consola",
        "recomendado": "Control adicional",
        "img_compra": "imagenes/consola.webp",
        "img_rec": "imagenes/control.webp"
    }
}


populares = ["Celular", "Consola"]


usuario_actual = "Marta"  

print(f"--- SISTEMA DE RECOMENDACIONES: {usuario_actual.upper()} ---")

if usuario_actual in usuarios_historial:
    puntuaciones = usuarios_historial[usuario_actual]
    max_puntuacion = max(puntuaciones)

    if max_puntuacion > 0:
        posicion = puntuaciones.index(max_puntuacion)
        categorias = ["celular", "portatil", "tv", "consola"]
        fav_key = categorias[posicion]
        
        datos = productos_datos[fav_key]
        
        print(f"-> Tu producto favorito detectado: {datos['nombre']}")
        print(f"-> Recomendación Amazon Style: ¡Compra unos {datos['recomendado']}!")
        print(f"   [Cargando imágenes: {datos['img_compra']} y {datos['img_rec']}]")


        if fav_key == "consola":
            print(f"-> NOTA: Tenemos descuentos en {productos_datos['consola']['recomendado']}.")


    else:
        print("-> Bienvenido. Como no tenemos historial tuyo, te sugerimos lo más vendido:")
        for p in populares:
            print(f"   * {p}")

else:
    print("Error: Usuario no registrado.")

print("-" * 45)