from scrapers.scraper_tarjeta import TarjetaScraper
import nodriver as uc
from configuracion import LINKS
import asyncio

class ServiceTarjeta:
    
    async def consulta_tarjeta(self, placa):
        self.scraper = TarjetaScraper()

        print(f"Iniciando consulta para {placa}")

        await self.scraper.iniciar_navegador()
        
        await self.scraper.abrir_pagina(LINKS["tarjeta"])
        
        await asyncio.sleep(15)

        await self.scraper.ingresar_placa(placa)
        print(f"Placa ingresada {placa}, esperando para hacer clic en buscar...")
        
        await asyncio.sleep(15)

        await self.scraper.click_buscar()
        
        await asyncio.sleep(10)
        
        src = await self.scraper.obtener_src_img()
        
        return src

        
    async def cerrar(self):
        print("Cerrando navegador...")
        await self.scraper.cerrar_navegador()
    
    