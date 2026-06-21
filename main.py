from telegram import Update
from configuracion import TOKEN
from telegram.ext import (ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters)
from handlers.handler_soat import soat
from handlers.handler_revision import revision
from handlers.handler_respuesta import recibir_respuesta
from handlers.handler_tarjeta import tarjeta
from handlers.handler_sutran import sutran
from handlers.handler_menu import start, info, consulta, datos, plima, pnorte, pcentro, psur, policial, servicios
from handlers.handler_gnv import gnv
from handlers.handler_sbs import sbs


app = (
    ApplicationBuilder()
    .token(TOKEN)
    .build()
)

app.add_handler(
    CommandHandler("soat", soat)
)

app.add_handler(
    CommandHandler("revision", revision)
)

app.add_handler(
    MessageHandler(
        filters.TEXT & ~filters.COMMAND,
        recibir_respuesta
    )
)

app.add_handler(
    CommandHandler("tarjeta", tarjeta)
)

app.add_handler(
    CommandHandler("sutran", sutran)
)

app.add_handler(
    CommandHandler("gnv", gnv)
)

app.add_handler(
    CommandHandler("sbs", sbs)
)


app.add_handler(
    CommandHandler(
        "start",
        start
    )
)

app.add_handler(
    CommandHandler(
        "info",
        info
    )
)

app.add_handler(
    CommandHandler(
        "consulta",
        consulta
    )
)

app.add_handler(
    CommandHandler(
        "datos",
        datos
    )
)

app.add_handler(
    CommandHandler(
        "plima",
        plima
    )
)

app.add_handler(
    CommandHandler(
        "pnorte",
        pnorte
    )
)

app.add_handler(
    CommandHandler(
        "pcentro",
        pcentro
    )
)

app.add_handler(
    CommandHandler(
        "psur",
        psur
    )
)

app.add_handler(
    CommandHandler(
        "policial",
        policial
    )
)



app.add_handler(
    CommandHandler(
        "servicios",
        servicios
    )
)


app.run_polling()

