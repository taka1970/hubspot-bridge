cat << 'EOF' > main.py
from fastapi import FastAPI, Request

app = FastAPI()

@app.post("/webhook/guesty")
async def handle_guesty_webhook(request: Request):
    """
    15分で作った試作品：Guestyからの通知を受け取り、HubSpotへ繋ぐ土台
    """
    payload = await request.json()
    reservation_id = payload.get("reservationId")
    
    print(f"【デモ成功】Guestyから予約ID: {reservation_id} を受信しました")
    
    return {"status": "success", "processed_id": reservation_id}
EOF