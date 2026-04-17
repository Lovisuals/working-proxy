import asyncio
import os
import random
import aiohttp
from aiohttp import web

async def forward_to_telegram(payload):
    # Add 0-3 seconds jitter
    await asyncio.sleep(random.uniform(0, 3))
    
    # Extract bot token from the path
    # Payload usually goes to /botTOKEN/sendMessage
    # But since we are a relay, we might receive the chat_id and text directly
    # Or mimic the Telegram API exactly.
    
    # For this implementation, we assume the client hits /botTOKEN/sendMessage on our relay
    # and we forward it to api.telegram.org/botTOKEN/sendMessage
    
    token = payload.get('token')
    chat_id = payload.get('chat_id')
    text = payload.get('text')
    parse_mode = payload.get('parse_mode', 'HTML')
    
    if not token or not chat_id:
        return
        
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    tg_payload = {
        "chat_id": chat_id,
        "text": text,
        "parse_mode": parse_mode
    }
    
    async with aiohttp.ClientSession() as session:
        for attempt in range(3):
            try:
                async with session.post(url, json=tg_payload, timeout=10) as resp:
                    if resp.status == 200:
                        return
                    print(f"[RELAY] TG Error: {resp.status}")
            except Exception as e:
                print(f"[RELAY] Attempt {attempt+1} failed: {e}")
                await asyncio.sleep(2)

async def handle_relay(request):
    try:
        data = await request.json()
        path = request.path
        
        # Extract token from /botTOKEN/sendMessage if present
        token = data.get('token')
        if not token and path.startswith('/bot'):
            token = path.split('/')[1].replace('bot', '', 1)
            
        data['token'] = token
        
        # Immediate response to client
        response = web.json_response({"status": "ok"})
        
        # Async forward
        asyncio.create_task(forward_to_telegram(data))
        
        return response
    except:
        return web.json_response({"status": "error"}, status=400)

app = web.Application()
app.router.add_post('/relay', handle_relay)
app.router.add_post('/bot{token}/sendMessage', handle_relay)


if __name__ == "__main__":
    web.run_app(app, port=int(os.environ.get("PORT", 8080)))
