from zipfile import ZipFile
from pathlib import Path

base=Path('/mnt/data/ShopeeRide')
(base/'css').mkdir(parents=True,exist_ok=True)
(base/'js').mkdir(exist_ok=True)

index="""<!DOCTYPE html><html><head><meta charset='UTF-8'><title>Shopee Ride</title>
<link rel='stylesheet' href='css/style.css'></head><body>
<header><h1>Shopee Ride</h1><nav><a href='index.html'>Beranda</a> <a href='booking.html'>Pesan</a></nav></header>
<div class='hero'><h2>Transportasi Cepat & Hemat</h2><button onclick="location.href='booking.html'">Pesan Sekarang</button></div>
</body></html>"""
booking="""<!DOCTYPE html><html><head><meta charset='UTF-8'><link rel='stylesheet' href='css/style.css'></head>
<body><h2>Pemesanan</h2><div class='map'>🗺️ Peta</div>
<input id='pick' placeholder='Lokasi Penjemputan'><input id='dest' placeholder='Lokasi Tujuan'>
<select id='svc'><option>Ride</option><option>Ride Hemat</option><option>Ride XL</option></select>
<button onclick='calc()'>Lanjut</button><script src='js/script.js'></script></body></html>"""
payment="""<!DOCTYPE html><html><head><meta charset='UTF-8'><link rel='stylesheet' href='css/style.css'></head>
<body><h2>Pembayaran</h2><p>Total: <span id='fare'>Rp18.000</span></p>
<select><option>ShopeePay</option><option>Tunai</option></select>
<button>Pakai Voucher</button>
<button onclick="location.href='tracking.html'">Pesan Shopee Ride</button></body></html>"""
tracking="""<!DOCTYPE html><html><head><meta charset='UTF-8'><link rel='stylesheet' href='css/style.css'></head>
<body><h2>Driver Ditemukan</h2><div class='card'><b>Budi Santoso</b><br>Motor: Honda Beat<br>Plat: BM1234XY</div>
<div class='track'><div id='dot'></div></div><script src='js/script.js'></script></body></html>"""
style="""body{font-family:Arial;margin:0;background:#f6f6f6}header{background:#ee4d2d;color:#fff;padding:15px}
nav a{color:#fff;margin:10px;text-decoration:none}.hero{text-align:center;padding:60px}.hero button,button{background:#ee4d2d;color:#fff;border:0;padding:10px 20px;border-radius:6px}
input,select{display:block;width:90%;margin:10px auto;padding:10px}.map,.track{height:220px;background:#ddd;margin:20px}.card{background:#fff;padding:15px;margin:20px}#dot{width:16px;height:16px;border-radius:50%;background:red;position:relative;top:100px;animation:m 6s linear infinite}@keyframes m{from{left:0}to{left:95%}}"""
js="""function calc(){location.href='payment.html';}"""
for name,txt in [('index.html',index),('booking.html',booking),('payment.html',payment),('tracking.html',tracking)]:
    (base/name).write_text(txt,encoding='utf-8')
(base/'css'/'style.css').write_text(style,encoding='utf-8')
(base/'js'/'script.js').write_text(js,encoding='utf-8')
zip_path='/mnt/data/ShopeeRide_Web.zip'
with ZipFile(zip_path,'w') as z:
    for p in base.rglob('*'):
        z.write(p,p.relative_to(base))
print(zip_path)
