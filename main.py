import pandas as pd
import smtplib
import time
from email.message import EmailMessage

# =========================
# CONFIGURATION
# =========================
SENDER_EMAIL = "meruva24102@iiitnr.edu.in"
APP_PASSWORD = "your_app_password_here"
RESUME_PATH = "Suraj_Meruva_Resume.pdf"
CSV_PATH = "professors.csv"

DELAY_SECONDS = 90   # 1.5 minutes between emails
MAX_EMAILS_PER_RUN = 15  # SAFE LIMIT PER DAY

# =========================
# LOAD DATA
# =========================
df = pd.read_csv(CSV_PATH)

# =========================
# SMTP LOGIN
# =========================
server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
server.login(SENDER_EMAIL, APP_PASSWORD)

sent_count = 0

for _, row in df.iterrows():
    if sent_count >= MAX_EMAILS_PER_RUN:
        print("Daily limit reached. Stop and resume tomorrow.")
        break

    name = row["Name"]
    to_email = row["Email"]
    research = row["Research"]

    msg = EmailMessage()
    msg["From"] = SENDER_EMAIL
    msg["To"] = to_email
    msg["Subject"] = "Summer Research Internship Inquiry"

    msg.set_content(f"""
Dear Professor {name},

I hope you are doing well. My name is Suraj Meruva, and I am a B.Tech student in Data Science and Artificial Intelligence at IIIT Naya Raipur.

I am writing to express my interest in a summer research internship under your guidance. I have been reading about your work on {research}, and I find it highly aligned with my academic interests.

My background includes experience in machine learning, algorithms, and scalable AI systems, along with hands-on work on multimodal ML pipelines, OCR-based analysis, explainable AI, and production-grade backends. I am currently working as an AI/ML Engineer on a real-world government deployment.

I have attached my resume for your reference and would be grateful if you could let me know if there is a possibility to work with you this summer.

Thank you for your time and consideration.

Best regards,
Suraj Meruva
B.Tech, Data Science & AI
IIIT Naya Raipur
meruva24102@iiitnr.edu.in
""")

    # Attach Resume
    with open(RESUME_PATH, "rb") as f:
        msg.add_attachment(
            f.read(),
            maintype="application",
            subtype="pdf",
            filename="Suraj_Meruva_Resume.pdf"
        )

    # Send email
    server.send_message(msg)
    sent_count += 1
    print(f"✅ Sent to {name} ({to_email})")

    time.sleep(DELAY_SECONDS)

server.quit()
print("🎉 All emails sent successfully.")
