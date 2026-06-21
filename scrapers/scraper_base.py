from playwright.async_api import async_playwright
from configuracion import HEADLESS
from utils.navegador import pausa, mover_mouse_suave


class BaseScraper:
    
    async def iniciar_navegador(self):
        self.playwright = await async_playwright().start()

        self.browser = await self.playwright.chromium.launch(
            headless=HEADLESS
        )
        self.page = await self.browser.new_page()


        print("Página abierta")
 
        
    async def abrir_pagina(self, link):
        await self.page.goto(link, wait_until="networkidle")
        
        await pausa()

        await mover_mouse_suave(self.page)

 
    async def cerrar_navegador(self):
        await self.browser.close()
        await self.playwright.stop()
    


