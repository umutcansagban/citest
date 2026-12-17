from app import app


def test_anasayfa():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200

"""
def test_kitap_listesi():
    client = app.test_client()
    cevap = client.get("/kitaplar")
    assert cevap.status_code == 200
    assert len(cevap.get_json()) == 3
"""

def test_kitaplari_listeler():
    client = app.test_client()
    yanit = client.get("/kitaplar")
    assert yanit.status_code == 200
    html = yanit.get_data(as_text=True)
    assert "Tutunamayanlar" in html

def test_kitap_guncelle():
    client = app.test_client()
    gonderilecek = {"gelen_baslik": "Yeni Başlık", "gelen_yazar": "Ayşe"}
    yanit = client.put("/kitap-guncelle/3",json=gonderilecek)
    assert yanit.status_code == 200
    html = yanit.get_data(as_text=True)
    assert "güncellendi" in html

def test_kitap_sil():
    client = app.test_client()
    gonderilecek = {}
    yanit = client.delete("/kitap-sil/3",json=gonderilecek)
    assert yanit.status_code == 200
    html = yanit.get_data(as_text=True)
    assert "silindi" in html


"""
python -m pip install virtualenv
python -m virtualenv venv
.\venv\Scripts\activate  
powershell yönetici aç
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
"""