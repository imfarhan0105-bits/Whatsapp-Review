from fastapi import FastAPI, Request
from fastapi.responses import Response
from twilio.twiml.messaging_response import MessagingResponse
from fastapi.middleware.cors import CORSMiddleware


from app.db import SessionLocal, engine
from app import models

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


conversations = {}  # Here we are storing the reviews


@app.get("/")
def root():
    return {"status": "backend running"}


@app.get("/api/reviews")
def get_reviews():
    db = SessionLocal()
    reviews = db.query(models.Review).all()
    db.close()
    return reviews


@app.post("/api/whatsapp/webhook")
async def whatsapp_webhook(request: Request):
    form = await request.form()
    user_number = form.get("From")
    user_message = form.get("Body").strip()

    twilio_resp = MessagingResponse()

    if user_number not in conversations:
        conversations[user_number] = {"step": 1}
        twilio_resp.message("Hi! Please enter your name.")
        return Response(content=str(twilio_resp), media_type="application/xml")

    session = conversations[user_number]

    if session["step"] == 1:
        session["name"] = user_message
        session["step"] = 2
        twilio_resp.message(f"Thanks {user_message}! Now enter the Product Name.")
        return Response(content=str(twilio_resp), media_type="application/xml")

    if session["step"] == 2:
        session["product"] = user_message
        session["step"] = 3
        twilio_resp.message("Great! Now please enter your review.")
        return Response(content=str(twilio_resp), media_type="application/xml")

    if session["step"] == 3:
        session["review"] = user_message

        db = SessionLocal()
        new_review = models.Review(
            contact_number=user_number,
            user_name=session["name"],
            product_name=session["product"],
            product_review=session["review"],
        )
        db.add(new_review)
        db.commit()
        db.close()

        conversations.pop(user_number)

        twilio_resp.message("Thank you! Your review has been saved.")
        return Response(content=str(twilio_resp), media_type="application/xml")
