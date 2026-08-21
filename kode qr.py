import qrcode

qr = qrcode.QRCode(
    version=5, #(1-40)
    error_correction=qrcode.constants.ERROR_CORRECT_L, # Tingkat koreksi kesalahan
    box_size=10, # Ukuran per kotak pixel
    border=4, # Tebal border
)

qr.add_data("Saya akan lawan")
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
img.save("qrcode.png")