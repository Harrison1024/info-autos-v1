import asyncio
from services.service_tarjeta import ServiceTarjeta
from telegram import Update
from telegram.ext import ContextTypes
from sessions.session_manager import session_manager
from utils.imagenes import eliminar_imagen, guardar_imagen


async def tarjeta(update: Update, context: ContextTypes.DEFAULT_TYPE):

    try:

        if len(context.args) == 0:
            await update.message.reply_text(
                "Debes enviar una placa.\nEjemplo:\n/tarjeta ABC123"
            )
            return

        placa = context.args[0].upper()

        chat_id = update.effective_chat.id
        
        service = ServiceTarjeta()
        
        await update.message.reply_text(
                "Realizando consulta, por favor espera un momento..."
            )
        
        ruta_imagen_tarjeta = await service.consulta_tarjeta(placa)
        
        ruta_tarjeta = guardar_imagen(ruta_imagen_tarjeta, placa)

        session_manager.crear(
            chat_id,
            {
                "service_name": "tarjeta",
                "service": service,
                "placa": placa
            }
        )

        with open(ruta_tarjeta, "rb") as foto:

            await update.message.reply_photo(
                photo=foto,
                caption=f"Tarjeta vehicular de la placa: {placa}\n"
            )
        
        eliminar_imagen(ruta_tarjeta)
        
        await update.message.reply_text(
            "Eso es todo por ahora. Si quieres consultar otra placa, usa el comando /tarjeta seguido de la placa.\nEjemplo:\n/tarjeta ABC123"
        )
        
    except Exception as e:

        await update.message.reply_text(
            f"Error: {e}"
        )
        
    finally:
        
        try:
            await service.cerrar()
        except Exception as e:
            print(e)

        print("Iniciando proceso de cierre de sesión...")
        
        if len(context.args) == 0:
            return
        else:
            session_manager.eliminar(chat_id)

        # session_manager.eliminar(chat_id)
        print("Sesión eliminada")
        await asyncio.sleep(15)

