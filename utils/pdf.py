import os
from reportlab.platypus import (SimpleDocTemplate, Table, TableStyle, Spacer, Paragraph, PageBreak, KeepTogether)
from reportlab.lib import colors
from reportlab.lib.pagesizes import landscape, A4
from reportlab.lib.styles import getSampleStyleSheet


def generar_historial_pdf(datos):

    placa = datos[0]["Placa"]

    ruta_pdf = os.path.abspath(
        f"historial_{placa}.pdf"
    )

    documento = SimpleDocTemplate(
        ruta_pdf,
        pagesize=landscape(A4),
        leftMargin=20,
        rightMargin=20,
        topMargin=20,
        bottomMargin=20
    )

    styles = getSampleStyleSheet()

    elementos = []

    titulo = Paragraph(
        f"<b>Historial de Certificados SOAT - {placa}</b>",
        styles["Title"]
    )

    elementos.append(titulo)
    elementos.append(Spacer(1, 15))

    # ============================
    # TABLA PRINCIPAL
    # ============================

    tabla_principal = [[
        "Compañía",
        "Estado",
        "Inicio",
        "Fin",
        "Placa",
        "Certificado",
        "Uso",
        "Clase"
    ]]

    for item in datos:

        tabla_principal.append([
            item.get("NombreCompania") or "",
            item.get("Estado") or "",
            item.get("FechaInicio") or "",
            item.get("FechaFin") or "",
            item.get("Placa") or "",
            item.get("NumeroPoliza") or "",
            item.get("NombreUsoVehiculo") or "",
            item.get("NombreClaseVehiculo") or ""
        ])

    tabla_pdf_principal = Table(
        tabla_principal,
        repeatRows=1
    )

    estilos_principal = [

        ("BACKGROUND", (0, 0), (-1, 0),
         colors.HexColor("#48269B")),

        ("TEXTCOLOR", (0, 0), (-1, 0),
         colors.white),

        ("FONTNAME", (0, 0), (-1, 0),
         "Helvetica-Bold"),

        ("FONTSIZE", (0, 0), (-1, 0),
         9),

        ("FONTNAME", (0, 1), (-1, -1),
         "Helvetica"),

        ("FONTSIZE", (0, 1), (-1, -1),
         8),

        ("GRID", (0, 0), (-1, -1),
         0.5, colors.grey),

        ("ALIGN", (0, 0), (-1, -1),
         "CENTER"),

        ("VALIGN", (0, 0), (-1, -1),
         "MIDDLE"),

        ("ROWBACKGROUNDS",
         (0, 1),
         (-1, -1),
         [colors.white,
          colors.HexColor("#F6F6F6")])
    ]

    for fila in range(1, len(tabla_principal)):

        estado = str(
            tabla_principal[fila][1]
        ).upper()

        if estado == "VIGENTE":

            estilos_principal.extend([
                (
                    "BACKGROUND",
                    (1, fila),
                    (1, fila),
                    colors.HexColor("#28A745")
                ),
                (
                    "TEXTCOLOR",
                    (1, fila),
                    (1, fila),
                    colors.white
                ),
                (
                    "FONTNAME",
                    (1, fila),
                    (1, fila),
                    "Helvetica-Bold"
                )
            ])

        elif estado == "VENCIDO":

            estilos_principal.extend([
                (
                    "BACKGROUND",
                    (1, fila),
                    (1, fila),
                    colors.HexColor("#DC3545")
                ),
                (
                    "TEXTCOLOR",
                    (1, fila),
                    (1, fila),
                    colors.white
                ),
                (
                    "FONTNAME",
                    (1, fila),
                    (1, fila),
                    "Helvetica-Bold"
                )
            ])

    tabla_pdf_principal.setStyle(
        TableStyle(estilos_principal)
    )

    elementos.append(
        Paragraph(
            "<b>Historial Principal</b>",
            styles["Heading2"]
        )
    )

    elementos.append(
        tabla_pdf_principal
    )

    # ============================
    # SEGUNDA PÁGINA
    # ============================

    elementos.append(
        PageBreak()
    )

    elementos.append(
        Paragraph(
            "<b>Detalles Adicionales</b>",
            styles["Heading2"]
        )
    )

    elementos.append(
        Spacer(1, 10)
    )

    tabla_detalles = [[
        "Tipo",
        "Fec. Creación",
        "Fec. Anulación",
        "Fec. Ctrl. Policial",
        "N° Asientos",
        "Modelo",
        "Marca"
    ]]

    for item in datos:

        tabla_detalles.append([
            item.get("TipoCertificado") or "",
            item.get("FechaCreacion") or "",
            item.get("FechaAnulacion") or "",
            item.get("FechaControlPolicial") or "",
            item.get("NumeroAsientos") or "",
            item.get("ModeloVehiculo") or "",
            item.get("MarcaVehiculo") or ""
        ])

    tabla_pdf_detalles = Table(
        tabla_detalles,
        repeatRows=1
    )

    estilos_detalles = [

        ("BACKGROUND", (0, 0), (-1, 0),
         colors.HexColor("#48269B")),

        ("TEXTCOLOR", (0, 0), (-1, 0),
         colors.white),

        ("FONTNAME", (0, 0), (-1, 0),
         "Helvetica-Bold"),

        ("FONTSIZE", (0, 0), (-1, 0),
         9),

        ("FONTNAME", (0, 1), (-1, -1),
         "Helvetica"),

        ("FONTSIZE", (0, 1), (-1, -1),
         8),

        ("GRID", (0, 0), (-1, -1),
         0.5, colors.grey),

        ("ALIGN", (0, 0), (-1, -1),
         "CENTER"),

        ("VALIGN", (0, 0), (-1, -1),
         "MIDDLE"),

        ("ROWBACKGROUNDS",
         (0, 1),
         (-1, -1),
         [colors.white,
          colors.HexColor("#F6F6F6")])
    ]

    tabla_pdf_detalles.setStyle(
        TableStyle(estilos_detalles)
    )

    elementos.append(
        tabla_pdf_detalles
    )

    documento.build(
        elementos
    )

    return ruta_pdf


def eliminar_historial_pdf(ruta):
    if os.path.exists(ruta):
        os.remove(ruta)
        print("Historial PDF eliminado")
    else:
        print("No se encontró el historial PDF para eliminar")


def generar_historial_revtec(datos):

    placa = datos[0]["PLACA"]

    ruta_pdf = os.path.abspath(
        f"historial_revtec_{placa}.pdf"
    )

    documento = SimpleDocTemplate(
        ruta_pdf,
        pagesize=landscape(A4),
        leftMargin=20,
        rightMargin=20,
        topMargin=20,
        bottomMargin=20
    )

    estilos = getSampleStyleSheet()

    elementos = []

    titulo_principal = Paragraph(
        f"""
        <para align='center'>
        <font size='18'>
        <b>HISTORIAL DE REVISIONES TÉCNICAS</b>
        </font>
        </para>
        """,
        estilos["Title"]
    )

    elementos.append(
        titulo_principal
    )

    elementos.append(
        Spacer(1, 10)
    )

    contador = 0
    cont_registros = 1
    posiciones =["ÚLTIMA", "PENÚLTIMA", "ANTEPENÚLTIMA", "TRASPENÚLTIMA"]

    for registro in datos:
        if cont_registros  < len(posiciones):
            ficha = crear_ficha_revtec(
                registro,
                estilos,
                posiciones[cont_registros-1]
            )
            cont_registros +=1
            
        else:
            posicion = "ANTERIOR"
            ficha = crear_ficha_revtec(
                registro,
                estilos,
                posicion
            )

        elementos.append(
            ficha
        )

        contador += 1

        if contador == 2:

            elementos.append(
                PageBreak()
            )

            contador = 0

    documento.build(
        elementos
    )

    return ruta_pdf


def crear_ficha_revtec(registro, estilos, posicion):

    gris = colors.HexColor("#E6E6E6")

    estado = registro["ESTADO"].upper()

    if estado == "VIGENTE":
        color_estado = "#28A745"

    elif estado == "VENCIDO":
        color_estado = "#E38521"

    else:
        color_estado = "#000000"

    titulo = Paragraph(
        f"""
        <para align='center'>
        <font size='14'>
        <b>{posicion} REVISIÓN</b>
        </font>
        </para>
        """,
        estilos["Normal"]
    )

    empresa = Table(
        [
            [
                Paragraph(
                    "<b>EMPRESA CERTIFICADORA</b>",
                    estilos["BodyText"]
                ),

                Paragraph(
                    "<b>DIRECCIÓN</b>",
                    estilos["BodyText"]
                )
            ],

            [
                Paragraph(
                    registro["SRAZONSOCENTCER"],
                    estilos["BodyText"]
                ),

                Paragraph(
                    registro["DIRECCION"],
                    estilos["BodyText"]
                )
            ]
        ],
        colWidths=[240, 480]
    )

    empresa.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0,0), (-1,0), gris),
                ("GRID", (0,0), (-1,-1), 0.6, colors.black),
                ("ALIGN", (0,0), (-1,0), "CENTER"),
                ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
            ]
        )
    )

    datos = Table(
        [
            [
                "PLACA",
                "CERTIFICADO",
                "DESDE",
                "HASTA",
                "RESULTADO",
                "ESTADO"
            ],

            [
                registro["PLACA"],
                registro["NRO_CERTI"],
                registro["REVISIONVIGENCIAINICIO"],
                registro["REVISIONVIGENCIAFINAL"],
                registro["RESULTADO"],

                Paragraph(
                    f"""
                    <para align='center'>
                    <font color='{color_estado}'>
                    <b>{registro["ESTADO"]}</b>
                    </font>
                    </para>
                    """,
                    estilos["BodyText"]
                )
            ]
        ],
        colWidths=[
            70,
            180,
            90,
            90,
            150,
            100
        ]
    )

    datos.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0,0), (-1,0), gris),
                ("GRID", (0,0), (-1,-1), 0.6, colors.black),
                ("ALIGN", (0,0), (-1,-1), "CENTER"),
                ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
            ]
        )
    )

    extra = Table(
        [
            [
                "ÁMBITO",
                "TIPO SERVICIO",
                "OBSERVACIÓN"
            ],

            [
                Paragraph(
                    registro["TIPO_AMBITO"],
                    estilos["BodyText"]
                ),

                Paragraph(
                    registro["TIPO_SERVICIO"],
                    estilos["BodyText"]
                ),

                Paragraph(
                    registro["OBSERVACION"],
                    estilos["BodyText"]
                )
            ]
        ],
        colWidths=[
            180,
            220,
            320
        ]
    )

    extra.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0,0), (-1,0), gris),
                ("GRID", (0,0), (-1,-1), 0.6, colors.black),
                ("ALIGN", (0,0), (-1,0), "CENTER"),
                ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
            ]
        )
    )

    return KeepTogether(
        [
            titulo,
            Spacer(1, 8),

            empresa,

            Spacer(1, 8),

            datos,

            Spacer(1, 8),

            extra,

            Spacer(1, 20)
        ]
    )


def bytes_to_pdf(pdf_bytes, placa):
    ruta_pdf = os.path.abspath(
        f"historial_revtec_{placa}.pdf"
    )
    
    with open(
        f"{ruta_pdf}",
        "wb"
    ) as f:

        f.write(pdf_bytes)

    print(
        f"PDF guardado: {placa}_record.pdf"
    )

    print(
        "Bytes:",
        len(pdf_bytes)
    )
    return ruta_pdf

