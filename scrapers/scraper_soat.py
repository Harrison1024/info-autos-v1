from playwright.async_api import async_playwright
from scrapers.scraper_base import BaseScraper
import time
from utils.navegador import pausa


class soatScraper(BaseScraper):
    
    def __init__(self):
        self.playwright = None
        self.browser = None
        self.page = None
        self.frame_soat = None
    
    async def preparar_consulta(self):
        self.frame_soat = await self.obtener_frame_soat(self.page)

        if self.frame_soat is None:
            raise Exception(
                "No se encontró el iframe del formulario SOAT"
            )

        await self.frame_soat.wait_for_selector(
            "#placa",
            timeout=15000
        )
        
        captcha = self.frame_soat.locator(".captcha-img")

        src_captcha = await captcha.get_attribute("src")

        if not src_captcha:
            raise Exception("No se encontró el captcha")
        
        return src_captcha


    async def consultar_datos(self, placa:str):
        await self.ingresar_placa(placa)
        
        await pausa()


    async def consultar(self, placa:str, captcha_usuario:str):
        await self.ingresar_placa(placa)
        
        await pausa()
        
        await self.ingresar_captcha(captcha_usuario)
        
        print("\nEsperando respuesta de la API...")
        
        datos = {}

        try:
            async with self.page.expect_response(
                lambda r: "/api/certificados/placa/" in r.url,
                timeout=15000
            ) as response_info:

                await self.frame_soat.locator(
                    "button[type='submit']"
                ).click()

            response = await response_info.value

            datos = await response.json()
            
        except Exception as e:
            print(f"\nERROR CAPTURANDO API: {e}")
            print("Consulta enviada")
            time.sleep(5)

            print("\n===== TEXTO ACTUAL =====\n")
            try:
                texto = await self.frame_soat.locator(
                    "body"
                ).inner_text()

            except Exception as e:
                print(f"Error leyendo contenido: {e}")
                
        print("\nProceso terminado")
        
        return datos


    async def obtener_frame_soat(self, page):

        for frame in page.frames:

            if (
                "consulta-soat" in frame.url
                and
                "webapp.apeseg.org.pe" in frame.url
            ):
                await frame.wait_for_selector(
                    "#placa",
                    timeout=15000
                )

                return frame

        raise Exception(
            "No se encontró el iframe del formulario SOAT"
        )


    async def ingresar_placa(self, placa:str):
        await self.frame_soat.locator(
            "#placa"
        ).fill(
            placa.strip().upper()
        )


    async def ingresar_captcha(self, captcha:str):
        await self.frame_soat.locator(
            "#captcha"
        ).fill(captcha)   

