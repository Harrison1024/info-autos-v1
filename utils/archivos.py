import os, json

def guardar_json(datos, placa):    
    ruta = os.path.dirname(os.path.abspath(__file__))
    ruta = os.path.join(ruta, f"placa_{placa}.json")
    
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=4)
        
    return ruta


def extraer_datos_json(ruta_json):
    with open(ruta_json, "r", encoding="utf-8") as f:
        datos = json.load(f)

    return datos


def eliminar_json(ruta):
    if os.path.exists(ruta):
        os.remove(ruta)
        print("JSON eliminado")
    else:
        print("No se encontró el JSON para eliminar")
   

def generar_web(data, placa):
    fila = data["rows"][0]

    # No existe información
    if fila["placaVehiculo"] is None:

        html = """
        <html>
        <body style="font-family: Arial; text-align:center; padding-top:100px;">
            <h1>CONSULTA GNV - FISE</h1>
            <h2>No se encontró información para la placa consultada</h2>
        </body>
        </html>
        """

    else:

        tiene_deuda = fila["montoPendiente"] > 0

        estado = (
            "🔴 DEUDA PENDIENTE"
            if tiene_deuda
            else "🟢 FINANCIAMIENTO PAGADO"
        )

        color_estado = (
            "#dc3545"
            if tiene_deuda
            else "#28a745"
        )

        recaudo = fila["recaudos"][0]

        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8">

            <style>

                body {{
                    font-family: Arial, sans-serif;
                    background: #f4f6f8;
                    padding: 30px;
                }}

                .contenedor {{
                    max-width: 1000px;
                    margin: auto;
                    background: white;
                    border-radius: 12px;
                    overflow: hidden;
                    box-shadow: 0 0 20px rgba(0,0,0,.15);
                }}

                .header {{
                    background: #0b3d91;
                    color: white;
                    text-align: center;
                    padding: 25px;
                    font-size: 28px;
                    font-weight: bold;
                }}

                .beneficiario {{
                    margin: 25px;
                    padding: 20px;
                    background: #eef3ff;
                    border-left: 6px solid #0b3d91;
                    border-radius: 8px;
                }}

                .estado {{
                    margin: 25px;
                    padding: 15px;
                    text-align: center;
                    color: white;
                    font-size: 24px;
                    font-weight: bold;
                    border-radius: 8px;
                    background: {color_estado};
                }}

                .grid {{
                    display:flex;
                    gap:20px;
                    margin:25px;
                }}

                .card {{
                    flex:1;
                    border:1px solid #ddd;
                    border-radius:8px;
                    padding:20px;
                }}

                .titulo {{
                    font-size:20px;
                    margin-bottom:15px;
                    color:#0b3d91;
                    font-weight:bold;
                }}

                table {{
                    width:100%;
                    border-collapse: collapse;
                }}

                th {{
                    background:#0b3d91;
                    color:white;
                    padding:10px;
                }}

                td {{
                    border:1px solid #ddd;
                    padding:10px;
                }}

                .tabla {{
                    margin:25px;
                }}

                .pendiente {{
                    color:red;
                    font-weight:bold;
                }}

                .footer {{
                    margin:25px;
                    text-align:right;
                    color:gray;
                }}

            </style>
        </head>

        <body>

            <div class="contenedor">

                <div class="header">
                    CONSULTA GNV - FISE
                </div>

                <div class="beneficiario">

                    <h2>{fila["nombreBeneficiario"]}</h2>

                    <b>DNI:</b> {fila["numeroDocumento"]}<br>
                    <b>Placa:</b> { fila["placaVehiculo"] if  fila["placaVehiculo"] != None else placa}

                </div>

                <div class="estado">
                    {estado}
                </div>

                <div class="grid">

                    <div class="card">

                        <div class="titulo">
                            Resumen Financiero
                        </div>

                        <p>
                            Financiamiento:
                            <b>S/ {fila["costoFinanciamiento"]:,.2f}</b>
                        </p>

                        <p>
                            Pagado:
                            <b>S/ {fila["montoPagado"]:,.2f}</b>
                        </p>

                        <p class="pendiente">
                            Pendiente:
                            S/ {fila["montoPendiente"]:,.2f}
                        </p>

                    </div>

                    <div class="card">

                        <div class="titulo">
                            Estado de deuda
                        </div>

                        <p>
                            Monto a la fecha:
                            <b>S/ {fila["montoCuotasTeorico"]:,.2f}</b>
                        </p>

                        <p>
                            Deuda vencida:
                            <b>S/ {fila["montoDeudaVencido"]:,.2f}</b>
                        </p>

                    </div>

                </div>

                <div class="tabla">

                    <div class="titulo">
                        Historial de recaudos
                    </div>

                    <table>

                        <tr>
                            <th>Tipo</th>
                            <th>Monto</th>
                            <th>Primer recaudo</th>
                            <th>Recargas</th>
                            <th>Último recaudo</th>
                        </tr>

                        <tr>
                            <td>{recaudo["tipoRecaudo"]}</td>
                            <td>S/ {recaudo["montoRecaudo"]:,.2f}</td>
                            <td>{recaudo["fechaPrimerRecaudo"]}</td>
                            <td>{recaudo["cantidadRecaudo"]}</td>
                            <td>{recaudo["fechaUltimoRecaudo"]}</td>
                        </tr>

                    </table>

                </div>

                <div class="footer">
                    Consulta realizada automáticamente
                </div>

            </div>

        </body>
        </html>
        """
        
    print("Cargo el resultado")
    return html
    
