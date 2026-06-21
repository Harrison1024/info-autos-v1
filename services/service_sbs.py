from scrapers.scraper_sbs import sbsScraper
from configuracion import LINKS
class ServiceSBS:
    
    async def consultar(self, placa:str):
        self.scraper = sbsScraper()
        
        await self.scraper.iniciar_navegador()
        await self.scraper.abrir_pagina(LINKS['sbs'])
        await self.scraper.preparando_consulta(placa)
        
        
    async def screenshot_new_page(self, seleccion:str, placa:str):
        ruta_screen = await self.scraper.consultar(seleccion, placa)
        return ruta_screen
    
    
    async def cerrar(self):
        await self.scraper.cerrar_navegador()
        
        