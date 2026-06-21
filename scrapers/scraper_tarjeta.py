from scrapers.scraper_base import BaseScraper
import nodriver as uc


class TarjetaScraper(BaseScraper):
 
    async def ingresar_placa(self, placa:str):
        campo = await self.page.select("#nroPlaca")

        if not campo:
            raise Exception("No se encontró el campo de placa")

        await campo.click()
        await campo.clear_input()
        await campo.send_keys(placa.upper())


    async def click_buscar(self):

        botones = await self.page.select_all("button")

        for boton in botones:

            texto = boton.text

            if texto and "Realizar Busqueda" in texto:
                await boton.click()
                return

        raise Exception("No se encontró el botón Buscar")


    async def obtener_src_img(self):

        img = await self.page.select("app-form-datos-consulta img")

        if not img:
            raise Exception("No se encontró la imagen")

        src = await img.apply("(el) => el.src")
    

        if not src.startswith("data:image"):
            raise Exception("La imagen no está en formato Base64")
        
        return src


    async def iniciar_navegador(self):
        self.browser = await uc.start()
    
        
    async def abrir_pagina(self, link):
        self.page = await self.browser.get(link)
        
        
    async def cerrar_navegador(self):

        if self.page:
            await self.page.close()
            
        print("Antes de stop")

        self.browser.stop()

        print("Después de stop")

        