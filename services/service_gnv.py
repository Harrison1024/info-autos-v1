import os
from scrapers.scraper_gnv import gnvScraper
from utils.archivos import generar_web
from configuracion import LINKS

class ServiceGNV:
    
    async def consulta_gnv(self, placa):
        self.scraper = gnvScraper()

        print(f"Iniciando consulta para {placa}")

        await self.scraper.iniciar_navegador()
        await self.scraper.abrir_pagina(LINKS["gnv"])

        data = await self.scraper.consultar(placa)
        
        return data
    
    
    async def screenshot_new_page(self, data, placa):
        html = generar_web(data, placa)
        pagina_reporte = await self.scraper.abrir_new_page(html)
        ruta = os.path.dirname(os.path.abspath(__file__))
        ruta = os.path.join(ruta, f"{placa}_gnv.png")
        
        await pagina_reporte.screenshot(
            path=ruta,
            full_page=True
        )
        return ruta


    async def cerrar(self):
        await self.scraper.cerrar_navegador()
       
        