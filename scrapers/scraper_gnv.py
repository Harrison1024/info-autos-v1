from playwright.async_api import async_playwright
from scrapers.scraper_base import BaseScraper
import asyncio, os
from utils.navegador import pausa


class gnvScraper(BaseScraper):
    
    def __init__(self):
        self.playwright = None
        self.browser = None
        self.page = None        
        
        
    async def iniciar_navegador(self):
        self.playwright = await async_playwright().start()

        self.browser = await self.playwright.chromium.launch(
            headless=False
        )
        self.page = await self.browser.new_page()


        print("Página abierta")
        
    
    async def consultar(self, placa:str):
        await pausa()
        await self.ingresar_placa(placa)
        await pausa()

        # Buscar        
        async with self.page.expect_response(
            lambda r: "buscarSaldo" in r.url
        ) as response_info:
            await self.page.click("#buscar-boton-saldo")

        response = await response_info.value

        data = await response.json()
        
        return data
    
    
    async def abrir_new_page(self, html):
        pagina_reporte = await self.browser.new_page()
        await pagina_reporte.set_content(html)
        return pagina_reporte


    async def ingresar_placa(self, placa:str):
        # Ingresar placa
        await self.page.fill(
            "#placaVehiculo",  # ajustar selector real
            placa
        )


