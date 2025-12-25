from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    hasil = ""
    if request.method == "POST":
        nama = request.form.get("nama")
        hasil = f"Hai, {nama}! Data berhasil dikirim menggunakan POST."

    # ⬇⬇ RETURN HARUS DI LUAR IF
    return render_template("index.html", hasil=hasil)

if __name__ == "__main__":
    app.run(debug=True)
