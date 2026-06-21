from telegram import Update
from telegram.ext import ContextTypes
from sessions.session_manager import session_manager
from handlers.handler_soat import procesar_captcha_soat
from handlers.handler_revision import procesar_captcha_revision
from handlers.handler_sbs import procesar_seleccion_sbs


async def recibir_respuesta(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    chat_id = update.effective_chat.id

    if not session_manager.existe(chat_id):
        return

    sesion = session_manager.obtener(chat_id)

    servicio = sesion["service_name"]

    if servicio == "soat":
        await procesar_captcha_soat(update, context)


    elif servicio == "revision":
        await procesar_captcha_revision(update, context)
        
    elif servicio == "sbs":
        await procesar_seleccion_sbs(update, context)
        
