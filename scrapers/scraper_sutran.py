from scrapers.scraper_base import BaseScraper
from urllib.parse import urlparse, parse_qs
from playwright.async_api import async_playwright


class SutranScraper(BaseScraper):
    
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
    
    
    async def obtener_captcha(self):
        captcha_src = await self.page.locator("#iimage").get_attribute("src")

        print("Captcha URL:", captcha_src)

        captcha = parse_qs(
            urlparse(captcha_src).query
        )["numAleatorio"][0]
        
        return captcha


    async def consultar(self, placa:str):
        
        captcha = await self.obtener_captcha()
        
        await self.ingresar_placa(placa)
                
        await self.ingresar_captcha(captcha)
        
        print("\nEsperando respuesta de la pagina...")
        
        # Buscar
        await self.page.click("#BtnBuscar")
        try:

            await self.page.locator(
                "#ibtnImprimir"
            ).wait_for(
                state="visible",
                timeout=30000
            )

        except Exception:
            print(
                f"No se encontraron registros para {placa}"
            )
            return None
        
        async with self.page.expect_popup() as popup_info:
            await self.page.click("#ibtnImprimir")

        popup = await popup_info.value

        await popup.wait_for_load_state(
            "networkidle"
        )

        pdf_bytes = await self.obtener_pdf(popup)
        
        await popup.close()
        
        print("\nConsulta terminada")
        
        return pdf_bytes


    async def obtener_pdf(self, popup):

        contenido = await popup.evaluate("""
        async () => {

            const response =
                await fetch(
                    window.location.href
                );

            const buffer =
                await response.arrayBuffer();

            return Array.from(
                new Uint8Array(buffer)
            );
        }
        """)

        return bytes(contenido)


    async def ingresar_placa(self, placa:str):
        await self.page.fill("#txtPlaca", placa.strip().upper())


    async def ingresar_captcha(self, captcha:str):
        await self.page.fill("#TxtCodImagen", captcha)


