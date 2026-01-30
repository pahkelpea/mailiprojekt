import smtplib

email = input("SAATJA MEIL: ")
saaja_email = input("SAAJA MEIL: ")

teema = input("TEEMA: ")
sonum = input("SÕNUM: ")

tekst = f"Subject: {teema}\n\n{sonum}"

server = smtplib.SMTP('smtp.gmail.com', 587)
server.starttls()

server.login(email, "smlu brlg mfoq tqfl")

server.sendmail(email, saaja_email, tekst)

print("email on saadetud" + saaja_email)