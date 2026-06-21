from services.service_sutran import ServiceSutran
from utils.pdf import bytes_to_pdf, eliminar_historial_pdf
from telegram import Update
from telegram.ext import ContextTypes
from sessions.session_manager import session_manager


async def sutran(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print("ENTRO A SUTRAN")

    try:

        if len(context.args) == 0:
            await update.message.reply_text(
                "Debes enviar una placa.\nEjemplo:\n/sutran ABC123"
            )
            return

        placa = context.args[0].upper()

        chat_id = update.effective_chat.id

        service = ServiceSutran()
        
        pdf_bytes = await service.consulta_sutran(placa)
        
        session_manager.crear(
            chat_id,
            {
                "service_name": "sutran",
                "service": service,
                "placa": placa
            }
        )
        
        ruta_pdf = bytes_to_pdf(pdf_bytes, placa)
        
        with open(ruta_pdf, "rb") as pdf:
            print("abriendo el pdf")
            print(ruta_pdf)

            await update.message.reply_document(
                document=pdf,
                filename=f"{placa}_record.pdf",
                caption=f"Historial de multas de sutran para {placa}"
            )
        
        eliminar_historial_pdf(ruta_pdf)
        
        await update.message.reply_text(
            "Eso es todo por ahora. Si quieres consultar otra placa, usa el comando /sutran seguido de la placa.\nEjemplo:\n/sutran ABC123"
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
        
        if len(context.args) == 0:
            return
        else:
            session_manager.eliminar(chat_id)
            
        


