print("Naumchuk Vladyslava, IT-31")

import qrcode

text = "Naumchuk Vladyslava, IT-31, vvladislavame.e@gmail.com"
image = qrcode.make(text)
image.save("contact.png")
print("saved: contact.png")