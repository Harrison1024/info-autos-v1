import random, asyncio


async def pausa(min_s=0.5, max_s=1.5):
    await asyncio.sleep(
        random.uniform(min_s, max_s)
    )


async def mover_mouse_suave(page):
    await page.mouse.move(
        random.randint(300, 500),
        random.randint(300, 500),
        steps=random.randint(10, 30)
    )

