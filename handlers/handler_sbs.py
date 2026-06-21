from services.service_sbs import ServiceSBS
from utils.imagenes import eliminar_imagen
from telegram import Update
from telegram.ext import ContextTypes
from sessions.session_manager import session_manager

async def sbs(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print("ENTRO A SBS")
    
    try:

        if len(context.args) == 0:
            await update.message.reply_text(
                "Debes enviar una placa.\nEjemplo:\n/sbs ABC123"
            )
            return

        placa = context.args[0].upper()

        chat_id = update.effective_chat.id

        service = ServiceSBS()
        
        await service.consultar(placa)
        
        session_manager.crear(
            chat_id,
            {
                "service_name": "sbs",
                "service": service,
                "placa": placa
            }
        )
        await update.message.reply_text(
                "Debes enviar el numero correspondiente al tipo de seguro:"
                "\n1 -> SOAT"
                "\n2 -> Vehicular"
                "\n3 -> CAT"
            )
     
    except Exception as e:

        print("ERROR:", e)

        await update.message.reply_text(
            f"Error: {e}"
        )
        try:
            await service.cerrar()
        except:
            pass

        session_manager.eliminar(chat_id)


async def procesar_seleccion_sbs(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print("ENTRO A SBS RESULTADO")

    chat_id = update.effective_chat.id

    if not session_manager.existe(chat_id):
        return
    
    seleccion = update.message.text.strip()

    sesion = session_manager.obtener(chat_id)
    
    if sesion["service_name"] != "sbs":
        return
    
    print(sesion)

    service = sesion["service"]
    placa = sesion["placa"]

    try:
        
        await update.message.reply_text(
            "Consultando..."
        )

        ruta_screenshot = await service.screenshot_new_page(seleccion, placa)
        if ruta_screenshot == None:
            return
        
        with open(ruta_screenshot, "rb") as foto:

            await update.message.reply_photo(
                photo=foto,
                caption=f"Resultados para placa {placa}"
            )

        eliminar_imagen(ruta_screenshot)

        await update.message.reply_text(
            "Eso es todo por ahora. Si quieres consultar otra placa, usa el comando /sbs seguido de la placa.\nEjemplo:\n/sbs ABC123"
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

