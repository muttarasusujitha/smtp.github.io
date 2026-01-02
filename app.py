import smtplib
import os
from dotenv import load_dotenv
load_dotenv()
EMAIL_HOST=os.getenv("EMAIL_HOST")
EMAIL_PORT=int(os.getenv("EMAIL_PORT"))
EMAIL_USER=os.getenv("EMAIL_USER")
EMAIL_PASSWORD=os.getenv("EMAIL_PASSWORD")
recipients=[
    "vprasannachakali92@gmail.com",
    "chandrasrilekhaoffical@gmail.com",
    
]
message="""Subject:Pothunamu pothunamu

Hello ,

Idhi official ga cheppalsina matter kaadu kani informal ga chepthunnam.

Memu Thirumala ki pothunnam. Ante full ga Govinda Govinda mode ON.
Mobile signals weak ga untayi, replies konchem slow avachu, brain peaceful ga untundi.

Ee rojullo calls miss avachu, WhatsApp replies late avachu, online kanipinchakapovachu.
Dayachesi ardham chesukuntaru ani korukuntunnam.

Kani tension padakandi. Mee andariki Swami vari darshanam lo special prayers pakka chestham.
Mee peru cheppi, mee problems cheppi, mee future kosam bonus prayers kuda chestham.

Return ayyaka laddulu expectations matram low pettukondi.
Darshanam important, laddulu secondary.

Take care ra batch.
Soon meet avudam with blessings and full energy.

Govinda Govinda,
Mee
Sujitha


Regards,
sujitha
"""

server=smtplib.SMTP(EMAIL_HOST,EMAIL_PORT)
server.starttls()

server.login(EMAIL_USER,EMAIL_PASSWORD)

for receiver in recipients:
    server.sendmail(
        EMAIL_USER,   #sender email
        receiver,     #receiver email
        message       #email content
    )
    print(f"Email sent successfully to {receiver}")
server.quit()