from playwright.async_api import async_playwright
from scrapers.scraper_base import BaseScraper
import os
from configuracion import tipo_seguro
from utils.navegador import pausa


class sbsScraper(BaseScraper):
    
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
        
    async def preparando_consulta(self, placa:str):
        await self.ingresar_placa(placa)
        await pausa()
        
        

    async def consultar(self, seleccion:str, placa:str):
        
        await self.ingresar_seleccion(seleccion)
        
        await self.page.click("#ctl00_MainBodyContent_btnIngresarPla")
        
        await pausa()
        
        ruta_screen = None
        
        print("Buscando imagen para imprimir")

        try:
            await self.page.wait_for_selector(
                "#ctl00_MainBodyContent_message_not_found",
                timeout=5000
            )

            # Ocultar footer
            await self.page.evaluate("""
                document.querySelector('.footer').style.display = 'none';
            """)
            print("Generando ruta para el message_not_found")
            # Sacando ScreenShot
            ruta_screen = os.path.dirname(os.path.abspath(__file__))
            ruta_screen = os.path.join(ruta_screen, f"{placa}_sbs.png")
            
            await self.page.screenshot(
                path=ruta_screen,
                full_page=True
            )
             
        except:
            
            imprimir = self.page.locator("a[href*='VerImpreso']")
            print("Abriendo ventana de imprimir")
            
            cantidad = await imprimir.count()

            print(f"Cantidad enlaces imprimir: {cantidad}")
            
            if await imprimir.count() > 0:

                print("Hay resultados")

                async with self.page.expect_popup() as popup_info:
                    await imprimir.click()

                popup = await popup_info.value

                await popup.wait_for_load_state("networkidle")

                print("Página de impresión abierta")
                
                ruta_screen = os.path.dirname(os.path.abspath(__file__))
                ruta_screen = os.path.join(ruta_screen, f"{placa}_sbs.png")
                
                print("Generando ruta para el contenido")
                
                await popup.screenshot(
                        path=ruta_screen,
                        full_page=True
                    )

        return ruta_screen        

    async def ingresar_placa(self, placa:str):
        await self.page.fill(
            "#ctl00_MainBodyContent_txtPlaca",  # ajustar selector real
            placa
        )


    async def ingresar_seleccion(self, seleccion:str):
        pos = int(seleccion) -1
        
        # Selecionar tipo de seguro
        if pos >= 0 and pos<=2:
            pass        
        else:
            pos = 0
            
        seleccion = tipo_seguro[pos]
        
        await self.page.locator(
            f"input[name='ctl00$MainBodyContent$rblOpcionesSeguros'][value='{seleccion}']"
        ).check()
        
        await pausa()


