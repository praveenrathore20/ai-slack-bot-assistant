from fastapi import APIRouter, Request
from slack_sdk import WebClient
from config import SLACK_BOT_TOKEN
from services.ai_service import generate_text

router = APIRouter()

client = WebClient(token=SLACK_BOT_TOKEN)

@router.post("/slack/events")
async def slack_events(request: Request):

    data = await request.json()

    # Slack URL Verification
    if data.get("type") == "url_verification":
        return {"challenge": data.get("challenge")}

    # Event Handling
    if "event" in data:
        event = data["event"]

        # Avoid bot loop
        if event.get("bot_id"):
            return {"ok": True}

        user_message = event.get("text")

        if user_message:
            ai_response = generate_text(user_message)

            client.chat_postMessage(
                channel=event["channel"],
                text=ai_response
            )

    return {"ok": True}