# InfoAutos V1

Bot de Telegram desarrollado en Python que centraliza consultas vehiculares peruanas desde múltiples fuentes oficiales.

Permite consultar información de SOAT, Revisiones Técnicas, Tarjeta de Propiedad, SUTRAN, SBS y GNV directamente desde Telegram.

## Demo

### Menú principal

![Menu](screenshots/screenshot01.png)

### Consulta de SOAT

![SOAT](screenshots/screenshot02.png)

### Resultado SOAT

![Resultado SOAT](screenshots/screenshot03.png)

### Consulta de Revisión Técnica

![Revision](screenshots/screenshot04.png)

### Tarjeta de Propiedad

![Tarjeta](screenshots/screenshot05.png)

### Consulta SUTRAN

![Sutran](screenshots/screenshot06.png)

### Consulta SBS

![SBS](screenshots/screenshot08.png)

## Características

- Consulta de SOAT
- Consulta de Tarjeta de Propiedad
- Consulta de Revisiones Técnicas
- Consulta de Infracciones SUTRAN
- Generación de reportes PDF
- Manejo de sesiones por usuario
- Arquitectura modular basada en servicios

## Tecnologías

- Python
- Playwright
- Telegram Bot API
- Pillow
- ReportLab
- Asyncio

## Estructura del Proyecto

```text
handlers/
scrapers/
services/
sessions/
utils/
main.py
```

## Instalación

### Crear entorno virtual

```bash
python -m venv venv
```

### Activar entorno virtual

Windows

```bash
venv\Scripts\activate
```

Linux / Mac

```bash
source venv/bin/activate
```

### Instalar dependencias

```bash
pip install -r requirements.txt
```

### Instalar navegadores Playwright

```bash
playwright install chromium
```

## Ejecución

```bash
python main.py
```

## Estado del Proyecto

Versión actual:

```text
V1.0
```

### Limitaciones actuales

- El captcha debe resolverse manualmente.
- No cuenta con OCR automático.
- Los llamados son individuales y no existe un reporte con multiples datos

## Autor

Harrison