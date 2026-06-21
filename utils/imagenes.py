import os, base64, asyncio
from PIL import Image, ImageDraw, ImageFont


def guardar_captcha(src):
    contenido_base64 = src.split(",")[1]
    
    ruta = os.path.dirname(os.path.abspath(__file__))
    ruta = os.path.join(ruta, "captcha.jpg")

    with open(ruta, "wb") as archivo:
        archivo.write(
            base64.b64decode(contenido_base64)
        )

    return ruta


def guardar_imagen(src, placa:str):
    encabezado, datos_base64 = src.split(",", 1)

    extension = "png"

    if "jpeg" in encabezado or "jpg" in encabezado:
        extension = "jpg"

    nombre_archivo = f"tarjeta_{placa}.{extension}"

    with open(nombre_archivo, "wb") as f:
        f.write(base64.b64decode(datos_base64))

    return os.path.abspath(nombre_archivo)


def eliminar_imagen(ruta):
    if os.path.exists(ruta):
        os.remove(ruta)
        print("Imagen eliminada")
    else:
        print("No se encontró la imagen para eliminar")
 

def generar_resumen_png(datos):

    registro = datos[0]

    # ---------------------------
    # CONFIGURACIÓN GENERAL
    # ---------------------------

    ANCHO_IMG = 800
    ALTO_IMG = 1150

    img = Image.new(
        "RGB",
        (ANCHO_IMG, ALTO_IMG),
        "#efefef"
    )

    draw = ImageDraw.Draw(img)

    try:

        titulo_font = ImageFont.truetype(
            "arial.ttf",
            42
        )

        texto_font = ImageFont.truetype(
            "arial.ttf",
            22
        )

        texto_bold = ImageFont.truetype(
            "arialbd.ttf",
            22
        )

    except:

        titulo_font = ImageFont.load_default()
        texto_font = ImageFont.load_default()
        texto_bold = ImageFont.load_default()

    # ---------------------------
    # TARJETA
    # ---------------------------

    card_x = 80
    card_y = 40
    card_w = 640
    card_h = 1100

    draw.rounded_rectangle(
        (
            card_x,
            card_y,
            card_x + card_w,
            card_y + card_h
        ),
        radius=20,
        fill="white"
    )

    # ---------------------------
    # TÍTULO CENTRADO
    # ---------------------------

    titulo = "Resultado de la Consulta"

    bbox = draw.textbbox(
        (0, 0),
        titulo,
        font=titulo_font
    )

    titulo_w = bbox[2] - bbox[0]

    draw.text(
        (
            card_x + (card_w - titulo_w) // 2,
            card_y + 35
        ),
        titulo,
        fill="#48269B",
        font=titulo_font
    )

    # ---------------------------
    # DATOS
    # ---------------------------

    campos = [
        ("Compañía", registro.get("NombreCompania") or ""),
        ("Estado", registro.get("Estado") or ""),
        ("Inicio", registro.get("FechaInicio") or ""),
        ("Fin", registro.get("FechaFin") or ""),
        ("Placa", registro.get("Placa") or ""),
        ("Certificado", registro.get("NumeroPoliza") or ""),
        ("Uso", registro.get("NombreUsoVehiculo") or ""),
        ("Clase", registro.get("NombreClaseVehiculo") or ""),
        ("Tipo", registro.get("TipoCertificado") or ""),
        ("Fec. Creación", registro.get("FechaCreacion") or ""),
        ("Fec. Anulación", registro.get("FechaAnulacion") or ""),
        ("Fec. Control\nPolicial", registro.get("FechaControlPolicial") or ""),
        ("Número de\nAsientos", registro.get("NumeroAsientos") or ""),
        ("Modelo de\nVehículo", registro.get("ModeloVehiculo") or ""),
        ("Marca", registro.get("MarcaVehiculo") or "")
    ]

    inicio_y = card_y + 130

    fila_h = 62

    left_w = 200

    # ---------------------------
    # TABLA
    # ---------------------------

    for i, (nombre, valor) in enumerate(campos):

        y = inicio_y + (i * fila_h)

        # Columna izquierda
        draw.rectangle(
            (
                card_x + 25,
                y,
                card_x + 25 + left_w,
                y + fila_h
            ),
            fill="#48269B"
        )

        # Columna derecha
        draw.rectangle(
            (
                card_x + 25 + left_w,
                y,
                card_x + card_w - 25,
                y + fila_h
            ),
            outline="#D0D0D0",
            fill="white"
        )

        # Etiqueta izquierda
        draw.multiline_text(
            (
                card_x + 38,
                y + 10
            ),
            nombre,
            fill="white",
            font=texto_bold,
            spacing=2
        )

        # Estado especial
        if nombre == "Estado":

            estado = str(valor).upper()

            badge_w = max(
                90,
                len(estado) * 16
            )

            badge_x = card_x + left_w + 45
            badge_y = y + 14

            draw.rounded_rectangle(
                (
                    badge_x,
                    badge_y,
                    badge_x + badge_w,
                    badge_y + 34
                ),
                radius=8,
                fill="#28A745"
            )

            draw.text(
                (
                    badge_x + 12,
                    badge_y + 4
                ),
                estado,
                fill="white",
                font=texto_bold
            )

        else:

            valor = str(valor)

            # Evitar que certificados largos rompan la tabla
            if nombre == "Certificado":

                if len(valor) > 26:
                    valor = valor[:26] + "..."

            draw.text(
                (
                    card_x + left_w + 45,
                    y + 16
                ),
                valor,
                fill="black",
                font=texto_font
            )

    # ---------------------------
    # GUARDAR
    # ---------------------------

    placa = registro.get(
        "Placa",
        "sin_placa"
    )

    ruta = os.path.abspath(
        f"soat_{placa}.png"
    )

    img.save(ruta)

    return ruta


def eliminar_resumen_jpg(ruta):
    if os.path.exists(ruta):
        os.remove(ruta)
        print("Resumen eliminado")
    else:
        print("No se encontró el resumen para eliminar")


def generar_resumen_revtec(datos):

    registro = datos[0]

    placa = registro["PLACA"]

    ruta_imagen = os.path.abspath(
        f"resumen_revtec_{placa}.jpg"
    )

    # ==================================================
    # CONFIGURACIÓN
    # ==================================================

    ancho = 1400
    alto = 560

    margen = 30

    fondo = (245, 245, 245)
    gris = (230, 230, 230)
    borde = (190, 190, 190)

    negro = (50, 50, 50)

    verde = (40, 167, 69)
    naranja = (227, 133, 33)

    imagen = Image.new(
        "RGB",
        (ancho, alto),
        fondo
    )

    draw = ImageDraw.Draw(imagen)

    try:

        titulo_font = ImageFont.truetype(
            "arialbd.ttf",
            26
        )

        header_font = ImageFont.truetype(
            "arialbd.ttf",
            20
        )

        texto_font = ImageFont.truetype(
            "arial.ttf",
            18
        )

    except:

        titulo_font = ImageFont.load_default()
        header_font = ImageFont.load_default()
        texto_font = ImageFont.load_default()

    # ==================================================
    # AUXILIAR
    # ==================================================

    def wrap_text(texto, max_chars):

        palabras = texto.split()

        lineas = []
        actual = ""

        for palabra in palabras:

            prueba = (
                actual + " " + palabra
            ).strip()

            if len(prueba) <= max_chars:
                actual = prueba
            else:
                lineas.append(actual)
                actual = palabra

        if actual:
            lineas.append(actual)

        return lineas

    # ==================================================
    # TITULO
    # ==================================================

    draw.text(
        (margen, 15),
        "ÚLTIMO DOCUMENTO REGISTRADO",
        fill=negro,
        font=titulo_font
    )

    y = 60

    # ==================================================
    # TABLA 1
    # EMPRESA + DIRECCIÓN
    # ==================================================

    h1 = 120

    c1 = 470
    c2 = 870

    draw.rectangle(
        [margen, y, margen+c1, y+h1],
        fill=gris,
        outline=borde
    )

    draw.rectangle(
        [margen+c1, y, margen+c1+c2, y+h1],
        fill=gris,
        outline=borde
    )

    draw.line(
        (margen, y+40, margen+c1+c2, y+40),
        fill=borde
    )

    draw.text(
        (margen+15, y+10),
        "EMPRESA CERTIFICADORA",
        fill=negro,
        font=header_font
    )

    draw.text(
        (margen+c1+15, y+10),
        "DIRECCIÓN",
        fill=negro,
        font=header_font
    )

    lineas_empresa = wrap_text_pixels(
        registro["SRAZONSOCENTCER"],
        c1 - 80,
        draw,
        texto_font
    )

    altura_linea = 24

    alto_total = len(lineas_empresa) * altura_linea

    texto_y = y + 80 - (alto_total // 2)

    for linea in lineas_empresa:

        bbox = draw.textbbox(
            (0, 0),
            linea,
            font=texto_font
        )

        w = bbox[2] - bbox[0]

        draw.text(
            (
                margen + (c1 - w) // 2,
                texto_y
            ),
            linea,
            fill=negro,
            font=texto_font
        )

        texto_y += altura_linea

    direccion = registro["DIRECCION"]

    lineas = wrap_text(
        direccion,
        55
    )

    texto_y = y + 52

    for linea in lineas:

        bbox = draw.textbbox(
            (0, 0),
            linea,
            font=texto_font
        )

        w = bbox[2] - bbox[0]

        draw.text(
            (
                margen + c1 + (c2 - w) // 2,
                texto_y
            ),
            linea,
            fill=negro,
            font=texto_font
        )

        texto_y += 24

    # ==================================================
    # TABLA 2
    # ==================================================

    y += 140

    columnas = [
        ("PLACA", 130),
        ("NRO DE CERTIFICADO", 310),
        ("VIGENTE DESDE", 220),
        ("VIGENTE HASTA", 220),
        ("RESULTADO INSPECCIÓN", 330),
        ("ESTADO", 130)
    ]

    alto_tabla = 95

    x = margen

    for titulo, ancho_col in columnas:

        draw.rectangle(
            [x, y, x+ancho_col, y+alto_tabla],
            fill=gris,
            outline=borde
        )

        draw.text(
            (x+12, y+12),
            titulo,
            fill=negro,
            font=header_font
        )

        x += ancho_col

    draw.line(
        (margen, y+45, ancho-margen, y+45),
        fill=borde
    )

    valores = [
        registro["PLACA"],
        registro["NRO_CERTI"],
        registro["REVISIONVIGENCIAINICIO"],
        registro["REVISIONVIGENCIAFINAL"],
        registro["RESULTADO"],
        registro["ESTADO"]
    ]

    x = margen

    for i, valor in enumerate(valores):

        ancho_col = columnas[i][1]

        color = negro

        if valor.upper() == "VIGENTE":
            color = verde

        elif valor.upper() == "VENCIDO":
            color = naranja

        bbox = draw.textbbox(
            (0, 0),
            valor,
            font=texto_font
        )

        texto_ancho = bbox[2] - bbox[0]

        draw.text(
            (
                x + (ancho_col - texto_ancho)//2,
                y + 60
            ),
            valor,
            fill=color,
            font=texto_font
        )

        x += ancho_col

    # ==================================================
    # TABLA 3
    # ==================================================

    y += 115

    columnas = [
        ("ÁMBITO", 350),
        ("TIPO DE SERVICIO", 520),
        ("OBSERVACIONES", 500)
    ]

    x = margen

    alto3 = 100

    for titulo, ancho_col in columnas:

        draw.rectangle(
            [x, y, x+ancho_col, y+alto3],
            fill=gris,
            outline=borde
        )

        draw.text(
            (x+12, y+12),
            titulo,
            fill=negro,
            font=header_font
        )

        x += ancho_col

    draw.line(
        (margen, y+45, ancho-margen, y+45),
        fill=borde
    )

    valores = [
        registro["TIPO_AMBITO"],
        registro["TIPO_SERVICIO"],
        registro["OBSERVACION"]
    ]

    x = margen

    for i, valor in enumerate(valores):

        ancho_col = columnas[i][1]

        if i == 2:

            lineas = wrap_text(
                valor,
                35
            )

            yy = y + 56

            for linea in lineas:

                bbox = draw.textbbox(
                    (0, 0),
                    linea,
                    font=texto_font
                )

                w = bbox[2] - bbox[0]

                draw.text(
                    (
                        x + (ancho_col - w)//2,
                        yy
                    ),
                    linea,
                    fill=negro,
                    font=texto_font
                )

                yy += 22

        else:

            bbox = draw.textbbox(
                (0, 0),
                valor,
                font=texto_font
            )

            w = bbox[2] - bbox[0]

            draw.text(
                (
                    x + (ancho_col - w)//2,
                    y + 60
                ),
                valor,
                fill=negro,
                font=texto_font
            )

        x += ancho_col

    imagen.save(
        ruta_imagen,
        quality=100
    )
    
    print("Imagen generada")

    return ruta_imagen


def wrap_text_pixels(
    texto,
    max_width,
    draw,
    font
):

    palabras = texto.split()

    lineas = []

    actual = ""

    for palabra in palabras:

        prueba = (
            actual + " " + palabra
        ).strip()

        bbox = draw.textbbox(
            (0, 0),
            prueba,
            font=font
        )

        ancho = bbox[2] - bbox[0]

        if ancho <= max_width:

            actual = prueba

        else:

            if actual:
                lineas.append(actual)

            actual = palabra

    if actual:
        lineas.append(actual)

    return lineas

