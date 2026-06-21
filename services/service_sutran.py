from scrapers.scraper_sutran import SutranScraper
from configuracion import LINKS

class ServiceSutran:
    
    async def consulta_sutran(self, placa):
        self.scraper = SutranScraper()

        print(f"Iniciando consulta para {placa}")

        await self.scraper.iniciar_navegador()
        await self.scraper.abrir_pagina(LINKS["sutran"])
        
        pdf_bytes = await self.scraper.consultar(placa)

        return pdf_bytes

        
    async def cerrar(self):
        await self.scraper.cerrar_navegador()
        
        