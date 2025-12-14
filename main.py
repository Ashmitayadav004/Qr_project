import qrcode as qr

img = qr.make("https://www.youtube.com/watch?v=Hy55Ij78amM&list=RDHy55Ij78amM&start_radio=1") 
img.save("Hey_Rama_youtube.png")
