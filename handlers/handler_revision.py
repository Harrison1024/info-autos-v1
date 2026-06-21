from services.service_revision import ServiceRevision
from utils.imagenes import guardar_captcha, eliminar_imagen, generar_resumen_revtec, eliminar_resumen_jpg
from utils.pdf import  eliminar_historial_pdf, generar_historial_revtec
from utils.archivos import guardar_json, extraer_datos_json, eliminar_json
from telegram import Update
from telegram.ext import ContextTypes
from sessions.session_manager import session_manager


async def revision(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print("ENTRO A REVISION")

    try:

        if len(context.args) == 0:
            await update.message.reply_text(
                "Debes enviar una placa.\nEjemplo:\n/revision ABC123"
            )
            return

        placa = context.args[0].upper()

        chat_id = update.effective_chat.id

        service = ServiceRevision()
        
        captcha_base64 = await service.consulta_revision(placa)
        
        ruta_captcha = guardar_captcha(captcha_base64)

        session_manager.crear(
            chat_id,
            {
                "service_name": "revision",
                "service": service,
                "placa": placa
            }
        )

        with open(ruta_captcha, "rb") as foto:

            await update.message.reply_photo(
                photo=foto,
                caption=f"Placa: {placa}\n\nEscribe el captcha."
            )
        
        eliminar_imagen(ruta_captcha)
        

    except Exception as e:

        print("ERROR:", e)

        await update.message.reply_text(
            f"Error: {e}"
        )
        await update.message.reply_text(
            "Por favor, intenta nuevamente dentro de unos minutos."
        )


async def procesar_captcha_revision(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print("ENTRO A RECIBIR CAPTCHA REVISION")


    chat_id = update.effective_chat.id

    if not session_manager.existe(chat_id):
        print("NO EXISTE SESION")
        return

    captcha = update.message.text.strip()

    sesion = session_manager.obtener(chat_id)
    if sesion["service_name"] != "revision":
        return
    print("SESION:")
    print(sesion)


    service = sesion["service"]
    placa = sesion["placa"]

    try:
        print("ANTES DE EXTRAER DATOS")

        datos = await service.extraer_datos(
            placa,
            captcha
        )

        print("DATOS RECIBIDOS:")
        print(type(datos))
        print(datos)

        ruta_json = guardar_json(datos, placa)

        print("JSON GUARDADO")

        datos = extraer_datos_json(ruta_json)

        print("JSON LEIDO")
        print(type(datos))

        ruta_imagen = generar_resumen_revtec(datos)

        print("IMAGEN GENERADA:", ruta_imagen)

        ruta_pdf = generar_historial_revtec(datos)

        print("PDF GENERADO:", ruta_pdf)
        

        with open(ruta_imagen, "rb") as foto:

            await update.message.reply_photo(
                photo=foto,
                caption=f"Resultados para placa {placa}"
            )
            
        with open(ruta_pdf, "rb") as pdf:

            await update.message.reply_document(
                document=pdf,
                filename=f"historial_{placa}.pdf",
                caption=f"Historial completo para placa {placa}"
            )

        eliminar_json(ruta_json)
        eliminar_resumen_jpg(ruta_imagen)
        eliminar_historial_pdf(ruta_pdf)
        
        await update.message.reply_text(
            "Eso es todo por ahora"
        )
        await update.message.reply_text(
            "Si quieres consultar otra placa, usa el comando /revision seguido de la placa."
        )
        
        
    except Exception as e:

        await update.message.reply_text(
            f"Error: {e}"
        )
        await update.message.reply_text(
            "Por favor, intenta nuevamente dentro de unos minutos."
        )

    finally:

        try:
            await service.cerrar()
        except:
            pass

        session_manager.eliminar(chat_id)


