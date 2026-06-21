from services.service_soat import ServiceSoat
from utils.imagenes import guardar_captcha, eliminar_imagen, generar_resumen_png, eliminar_resumen_jpg
from utils.pdf import generar_historial_pdf, eliminar_historial_pdf
from utils.archivos import guardar_json, extraer_datos_json, eliminar_json
from telegram import Update
from telegram.ext import ContextTypes
from sessions.session_manager import session_manager


async def soat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print("ENTRO A SOAT")

    try:
        
        if len(context.args) == 0:
            await update.message.reply_text(
                "Debes enviar una placa.\nEjemplo:\n/soat ABC123"
            )
            
            return

        placa = context.args[0].upper()

        chat_id = update.effective_chat.id

        service = ServiceSoat()
        
        (captcha_base64) = await service.consulta_soat(placa)
        
        ruta_captcha = guardar_captcha(captcha_base64)

        session_manager.crear(
            chat_id,
            {
                "service_name": "soat",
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


async def procesar_captcha_soat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print("ENTRO A RECIBIR CAPTCHA SOAT")

    chat_id = update.effective_chat.id
    

    if not session_manager.existe(chat_id):
        return

    captcha = update.message.text.strip()

    sesion = session_manager.obtener(chat_id)
    
    if sesion["service_name"] != "soat":
        return
    
    print(sesion)

    service = sesion["service"]
    placa = sesion["placa"]

    try:

        await update.message.reply_text(
            "Consultando..."
        )

        datos = await service.extraer_datos(
            placa,
            captcha
        )

        ruta_json = guardar_json(datos, placa)
        datos = extraer_datos_json(ruta_json)
        ruta_imagen = generar_resumen_png(datos)
        ruta_pdf = generar_historial_pdf(datos)
        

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
            "Eso es todo por ahora. Si quieres consultar otra placa, usa el comando /soat seguido de la placa.\nEjemplo:\n/soat ABC123"
        )
        
        
    except Exception as e:

        await update.message.reply_text(
            f"Error: {e}"
        )

    finally:

        try:
            await service.cerrar()
        except:
            pass

        session_manager.eliminar(chat_id)


