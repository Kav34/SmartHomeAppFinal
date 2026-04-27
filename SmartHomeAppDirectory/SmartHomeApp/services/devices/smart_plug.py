"""FILE FOR smart plug logic"""
import asyncio, os
from kasa import Discover
from dotenv import load_dotenv
from services.config import load_config

load_dotenv()

#Gets plug credentials from env file which stores them for authentication of the plug - plug for development uses KLAP which requires it
USERNAME = os.getenv("TAPO_USERNAME")
PASSWORD = os.getenv("TAPO_PASSWORD")
PLUG_IP = os.getenv("PLUG_IP")

async def get_plug():
    config = load_config()
    username = config.get('tapo_username') or os.getenv("TAPO_USERNAME")#loads config.json to get the username or if empty default to .env 
    password = config.get('tapo_password') or os.getenv("TAPO_PASSWORD")
    plug_ip = config.get('plug_ip') or os.getenv("PLUG_IP")
    
    if not all([username,password,plug_ip]):
        raise Exception('plug credentials have not been configured')
    #connects to the plug - returns the plugs
    dev = await Discover.discover_single(plug_ip, username=username, password=password)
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