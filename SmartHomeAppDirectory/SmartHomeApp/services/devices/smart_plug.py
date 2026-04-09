"""FILE FOR smart plug logic"""
import asyncio, os
from kasa import Discover
from dotenv import load_dotenv

load_dotenv()

USERNAME = os.getenv("TAPO_USERNAME")
PASSWORD = os.getenv("TAPO_PASSWORD")
PLUG_IP = os.getenv("PLUG_IP")

async def get_plug():
    #connects to the plug - returns the plugs
    dev = await Discover.discover_single(PLUG_IP, username=USERNAME, password=PASSWORD)
    await dev.update()
    return dev

#@app.route("/status")
def status():
    async def _status():
        dev = await get_plug()
        return dev.is_on
    return asyncio.run(_status())
    

#@app.route("/on", methods=["POST"])
def turn_on():
    async def _on():
        dev = await get_plug()
        await dev.turn_on()
    asyncio.run(_on())
   # return jsonify({"success": True, "is_on": True})


#@app.route("/off", methods=["POST"])
def turn_off():
    async def _off():
        dev = await get_plug()
        await dev.turn_off()
    asyncio.run(_off())
   # return jsonify({"success": True, "is_on": False})