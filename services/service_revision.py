from scrapers.scraper_revision import RevisionScraper
from configuracion import LINKS

class ServiceRevision:
    
    async def consulta_revision(self, placa):
        self.scraper = RevisionScraper()

        print(f"Iniciando consulta para {placa}")

        await self.scraper.iniciar_navegador()
        await self.scraper.abrir_pagina(LINKS["revision"])

        captcha_base64 = await self.scraper.preparar_consulta()

        await self.scraper.consultar_datos(placa)
        
        return captcha_base64

    async def extraer_datos(self, placa, captcha_usuario):
        datos = await self.scraper.consultar(placa, captcha_usuario)
        return datos
        
    async def cerrar(self):
        await self.scraper.cerrar_navegador()
  
        