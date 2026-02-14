import pyotp
import qrcode

secret = pyotp.random_base32()
print("Your Secret Key:", secret)

totp = pyotp.TOTP(secret)

uri = totp.provisioning_uri(name="MyEV", issuer_name="EVSecurity")
qr = qrcode.make(uri)
qr.save("ev_qr.png")

print("QR code saved as ev_qr.png")
