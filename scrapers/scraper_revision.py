from scrapers.scraper_base import BaseScraper
import time
from utils.navegador import pausa
import asyncio
import json


class RevisionScraper(BaseScraper):
    
    def __init__(self):
        self.playwright = None
        self.browser = None
        self.page = None
        self.frame_soat = None
    
    
    async def preparar_consulta(self):
        src_captcha = await self.page.locator(
            "#imgCaptcha"
        ).get_attribute("src")

        if not src_captcha:
            raise Exception("No se encontró el captcha")
        
        return src_captcha


    async def consultar_datos(self, placa:str):
        await self.ingresar_tipo_busqueda()
        await self.ingresar_placa(placa)
        
        await pausa()


    async def consultar(self, placa:str, captcha_usuario:str):
        await self.ingresar_placa(placa)
        
        await pausa()
        
        await self.ingresar_captcha(captcha_usuario)
        
        print("\nEsperando respuesta de la API...")
        response_data = None
        
        datos = {}
        
        self.page.on(
            "response",
            lambda r: print("RESPUESTA:", r.url)
        )
        try:
            async with self.page.expect_response(
                lambda r: "JrCITVConsultarFiltro" in r.url,
                timeout=15000
            ) as response_info:

                await self.page.locator("#btnBuscar").click()

            response = await response_info.value

            print("Respuesta capturada:")
            print(response.url)

            response_data = await response.json()

            print(response_data)

            if not response_data["orStatus"]:
                print("Consulta sin resultados")
                return

            datos = json.loads(
                response_data["orResult"][0]
            )

        except Exception as e:
            print(f"\nERROR CAPTURANDO API: {e}")
            print("Consulta enviada")
            time.sleep(5)

        print("\nProceso terminado")

        return datos


    async def ingresar_tipo_busqueda(self):
        await self.page.select_option(
            "#selBUS_Filtro",
            value="1"
        )


    async def ingresar_placa(self, placa:str):
        await self.page.fill(
            "#texFiltro",
            placa
        )

        
    async def ingresar_captcha(self, captcha:str):
        await self.page.fill(
            "#texCaptcha",
            captcha
        )   

