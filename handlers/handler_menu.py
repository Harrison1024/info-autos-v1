from telegram import Update
from telegram.ext import ContextTypes


# Incio del bot
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hola, soy tu asistente para consultas vehiculares.\n"
        "Usa el comando /info para conocer los comandos disponibles para los links a los diferentes portales de informacion.\n"
        "Usa el comando /servicios para conocer los servicios disponibles para obtener informacion de forma directa.\n"
    )


# Comandos de información y enlaces
async def info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hola, este es el bot de tramites y enlaces para obtener informacion vehicular\n"
        "Acontinuacion tienes los comandos utiles que puedes usar:\n\n"
        "1. Comados para enlaces:\n"
        "- /consulta : Conoce al propietario vigente(SOAT, consulta e impuesto vehicular)\n"
        "- /plima : Encuentra Papeletas Lima, Callao, SUTRAN, ATU, Foto papeletas (FotoPit)\n"
        "- /datos : Consulta vehicular: Accidentes, Revisión técnica vehicular, Deuda de vehículo con GNV, Vigencia de tanque GNV, Cambio de placa\n"
        "- /pnorte : Papeletas en norte Peru: Trujillo, Cajamarca, Chimbote, Chiclayo, Chachapoyas, Jaen, Piura, Tumbes, Tarapoto.\n"
        "- /pcentro : Papeletas en centro de Peru: Huancayo, Pucallpa, Huanuco, Andahuaylas\n"
        "- /psur : Papeletas en sur de Peru: Arequipa, Cusco, Ayacucho, Puno\n"
        " /policial : Consulta vehicular: Descargar tarjeta de propiedad, requisitoria por robo PNP, Permiso de lunas polarizadas, Orden de captura por robo o deuda\n"
        
    )
    
    
async def consulta(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Conoce al propietario vigente:\n"
        "- Consulta Vehicular: https://consultavehicular.sunarp.gob.pe/consulta-vehicular/inicio\n"
        "- Impuesto Vehicular: https://www.sat.gob.pe/VirtualSAT/principal.aspx?mysession=%2fkXttmyGbViC4eScebKDZ%2b7zxli%2bnKXbDliLSVM%2bG18%3d\n"
        "- Consulta de SOAT: https://www.apeseg.org.pe/consultas-soat/\n\n"
        )


async def datos(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Consulta vehicular: Accidentes, Revisión técnica vehicular, Deuda de vehículo con GNV, Vigencia de tanque GNV, Cambio de placa\n"
        "- Inspección Vehicular MTC: https://rec.mtc.gob.pe/Citv/ArConsultaCitv\n"
        "- Deudas GNV FISE: https://fise.minem.gob.pe:23308/consulta-taller/pages/consultaTaller/inicio\n"
        "- Vigencia de Tanque GNV: https://vh.infogas.com.pe/\n"
        "- Verificar estado de Placa: https://www.placas.pe/#/home/verificarEstadoPlaca\n"
        "- Accidentes por SOAT: https://servicios.sbs.gob.pe/reportesoat/\n"
        "- Accidentes por Seguro vehicular: https://servicios.sbs.gob.pe/reportesoat/\n\n"
    )
    

async def plima(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Encuentra Papeletas Lima, Callao, SUTRAN, ATU, Foto papeletas (FotoPit)\n"
        "- Papeletas en SAT Lima: https://www.sat.gob.pe/VirtualSAT/modulos/papeletas.aspx?mysession=asvkbDifaGUA2pfWwR%2bqHwfUtx%2bMmIO%2fVcb9SWKjZ4w%3d\n"
        "- Papeletas en Callao: https://pagopapeletascallao.pe/\n"
        "- Papeletas en SUTRAN: https://www.sutran.gob.pe/consultas/record-de-infracciones/record-de-infracciones/\n"
        "- Monto de Papeletas SUTRAN: https://www.sutran.gob.pe/consultas/record-de-infracciones/verifica-tu-infraccion/\n"
        "- Multas ATU: https://pasarela.atu.gob.pe/#\n"
        "- Fotopapeletas PIT: http://www.pit.gob.pe/pit2007/EstadoCuentaVelocidad.aspx\n\n"
        )

    
async def pnorte(update: Update, context: ContextTypes.DEFAULT_TYPE): 
    await update.message.reply_text(
        "Papeletas en norte Peru: Trujillo, Cajamarca, Chimbote, Chiclayo, Chachapoyas, Jaen, Piura, Tumbes, Tarapoto.\n"
        "- Papeletas en SAT Trujillo: https://satt.gob.pe/servicios/record-de-infracciones\n"
        "- Papeletas en Piura: http://www.munipiura.gob.pe/consulta-de-multas-de-transito#buscar-por-placa\n"
        "- Papeletas en Tarapoto: https://www.sat-t.gob.pe/\n"
        "- Papeletas en Chiclayo: https://virtualsatch.satch.gob.pe/virtualsatch/record_infracciones/buscar_placa_\n"
        "- Papeletas en Cajamarca: https://www.satcajamarca.gob.pe/#/\n"
        "- Papeletas en Chachapoyas: https://app.munichachapoyas.gob.pe/servicios/consulta_papeletas/app/papeletas.php\n\n"
    )
    
    
async def pcentro(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Papeletas centro de Peru: Huancayo, Pucallpa, Huanuco, Andahuaylas\n"
        "- Papeletas en Huancayo: http://sathuancayo.fortiddns.com:888/VentanillaVirtual/ConsultaPIT.aspx\n"
        "- Papeletas en Huánuco: https://www.munihuanuco.gob.pe/wp-content/servicios/transportes/gt_papeletas.php\n"
        "- Papeletas en Pucallpa: https://automotor.pe/consulta-vehicular/#\n"
        "- Papeletas en Andahuaylas: https://muniandahuaylas.gob.pe/consultar-papeleta/\n\n"
    )
    
    
async def psur(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Papeletas sur de Peru: Ica, Arequipa, Cuzco, Tacna, Ayacucho, Puno\n"
        "- Papeletas en Ica: https://m.satica.gob.pe/\n"
        "- Papeletas en Arequipa: https://www.muniarequipa.gob.pe/oficina-virtual/c0nInfrPermisos/faltas/papeletas.php\n"
        "- Papeletas en Cusco: https://cusco.gob.pe/informatica/index.php/\n"
        "- Papeletas en Tacna: https://www.munitacna.gob.pe/pagina/sf/servicios/papeletas\n"
        "- Papeletas en Ayacucho: https://www.muniauxacucho.gob.pe/consulta-papeletas/\n"
        "- Papeletas en Puno: https://www.munipuno.gob.pe/consulta-papeletas/\n\n"
    )


async def policial(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Consulta vehicular: Descargar tarjeta de propiedad, requisitoria por robo PNP, Permiso de lunas polarizadas, Orden de captura por robo o deuda\n"
        "- Descargar TIVE Sunarp: https://www.sunarp.gob.pe/serviciosenlinea/portal/tarjeta-de-identificacion-vehicular-electronica-tive.html\n"
        "- Permiso de Lunas Polarizadas: https://sistemas.policia.gob.pe/consultalunas/ConsultarServicioLunas\n"
        "- Consulta robo PNP: https://sistemas1.policia.gob.pe/ConsultaPVR/ErrorSesion.aspx\n"
        "- Orden de captura SAT Lima: https://www.sat.gob.pe/VirtualSAT/principal.aspx?mysession=8QduqIL0JVCYoUtsKsI4LoDx73VGLXObdvYbjhAea%2fs%3d\n"
    )


# Servicio de consulta y manejo de sesiones
async def servicios(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "A continuacion se muestran los servicios proporciados por el bot:\n"
        "1. Usa el comando /soat seguido de la placa para recibir la infomacion del SOAT.\nEjemplo:\n/soat ABC123\n"
        "2. Usa el comando /revision seguido de la placa para recibir la infomacion de la Revision Tecnica.\nEjemplo:\n/revision ABC123\n"
        "3. Usa el comando /tarjeta seguido de la placa para recibir la tarjeta de propiedad del vehiculo.\nEjemplo:\n/tarjeta ABC123\n"
        "4. Usa el comando /sutran seguido de la placa para recibir la infomacion de las papeletas en SUTRAN.\nEjemplo:\n/sutran ABC123\n"
        "5. Usa el comando /gnv seguido de la placa para recibir la infomacion de las deudas por implementacion de GNV.\nEjemplo:\n/gnv ABC123\n"
        "6. Usa el comando /sbs seguido de la placa para recibir la infomacion de Papeletas segun el tipo de seguro.\nEjemplo:\n/sbs ABC123\n"
    )


