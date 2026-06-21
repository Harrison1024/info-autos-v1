from services.service_gnv import ServiceGNV
from utils.imagenes import eliminar_imagen
from telegram import Update
from telegram.ext import ContextTypes
from sessions.session_manager import session_manager


async def gnv(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print("ENTRO A GNV")

    try:

        if len(context.args) == 0:
            await update.message.reply_text(
                "Debes enviar una placa.\nEjemplo:\n/soat ABC123"
            )
            return

        placa = context.args[0].upper()

        chat_id = update.effective_chat.id
        service = ServiceGNV()
        
        session_manager.crear(
            chat_id,
            {
                "service_name": "gnv",
                "service": service,
                "placa": placa
            }
        )
        
        data = await service.consulta_gnv(placa)
        ruta_imagen = await service.screenshot_new_page(data, placa)
        
        with open(ruta_imagen, "rb") as foto:

            await update.message.reply_photo(
                photo=foto,
                caption=f"Resultados para la placa: {placa}"
            )
        
        eliminar_imagen(ruta_imagen)
        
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

