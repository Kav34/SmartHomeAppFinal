from flask import Flask
from kasa import Discover
import asyncio, os
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)

async def toggle_plug():
    devices = await Discover.discover(
        username=os.getenv("TPLINK_USERNAME"),
        password=os.getenv("TPLINK_PASSWORD")
    )
    for dev in devices.values():
        await dev.update()
        if dev.is_on:
            await dev.turn_off()
        else:
            await dev.turn_on()

@app.route("/toggle", methods=["POST"])
def toggle():
    asyncio.run(toggle_plug())
    return {"status": "ok"}