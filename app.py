from flask import Flask,request,render_template
# flask.py modulundan Flask sınıfını içeri dahil eder.
import sqlite3

app = Flask(__name__)
app.json.ensure_ascii = False

@app.get("/")
def ana_sayfa():
    return render_template("anasayfa.html")

@app.get("/hakkinda")
def hakkinda():
    return "burası hakkında sayfası"

def baglan():
    baglanti = sqlite3.connect("db.db")
    baglanti.row_factory = sqlite3.Row
    return baglanti

@app.get("/kitaplar")
def kitap_listesi():
    baglanti = baglan()
    kitaplar_db = baglanti.execute("select * from kitaplar").fetchall()
    baglanti.close()
    sayfa_veri=[]
    for satir in kitaplar_db:
        sayfa_veri.append(dict(satir))
    return render_template("kitaplar.html",kitap_liste = sayfa_veri )

@app.route("/kitap-ekle",methods=["POST","GET"])
def kitap_ekle():
    if request.method == "POST":
        gelen_baslik = request.form.get("kitap_baslik")
        gelen_yazar = request.form.get("kitap_yazar")
        
        baglanti = baglan()
        baglanti.execute("insert into kitaplar (baslik, yazar) values(?,?)",
                        (gelen_baslik,gelen_yazar))
        baglanti.commit()
        baglanti.close()

        return "kitap eklendi"
    elif request.method == "GET":
        return render_template("kitap_ekle.html")


@app.get("/kitaplar/<int:kitap_id>")
def kitap_getir_by_id(kitap_id):
    try:
        baglanti = baglan()
        kitaplar_db = baglanti.execute("select * from kitaplar").fetchall()
        baglanti.close()
        sayfa_veri=[]
        for satir in kitaplar_db:
            sayfa_veri.append(dict(satir))

        for k in sayfa_veri:
            try:
                if k[str(kitap_id)].id == kitap_id:
                    return k
            except:
                pass
        return "test"
    except IndexError:
        return "Aradığınız kitap bulunamadı"


@app.put("/kitap-guncelle/<int:kitap_id>")
def kitap_guncelle(kitap_id):
    veri = request.get_json(silent=True)
    baglanti = baglan()
    baglanti.execute("Update kitaplar set baslik=?, yazar=? where id = ?",
                        (veri["gelen_baslik"],veri["gelen_yazar"], kitap_id))
    baglanti.commit()
    baglanti.close()

    return "Kitap güncellendi"

@app.delete("/kitap-sil/<int:kitap_id>")
def kitap_sil(kitap_id):
    baglanti = baglan()
    baglanti.execute("Delete from kitaplar where id = ?",str(kitap_id))
    baglanti.commit()
    baglanti.close()

    return "Kitap silindi"


if __name__ == "__main__": # eğer çalıştırılan modül bu modul (app.py) ise
    app.run(host="0.0.0.0",debug=True)

#http://127.0.0.1:5000/ adresinde merhaba kütüphane mesajı görünür.

#http://172.19.14.92:5000/