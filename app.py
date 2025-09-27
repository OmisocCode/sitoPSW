from flask import Flask, render_template, request, redirect, url_for
from cripta import cripta_e_aggiungi, leggi_e_decripta, leggi_dati_utente, cripta_e_aggiungi_sito, cripta_e_modifica, elimina_sito

app = Flask(__name__)

@app.route('/')
def home():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # Costruzione stringa username-password
        combo = f"{username}-{password}"
        
        # Leggere le righe del file users.txt
        #with open('users.txt', 'r') as f:
        #    lines = [line.strip() for line in f.readlines()]
        lines=leggi_e_decripta('users.txt')
        
        if combo in lines:
            # Se trovato -> vai alla pagina personale
            return redirect(url_for('psw', username=username))
        else:
            # Altrimenti vai alla pagina di errore
            return redirect(url_for('errore'))
            
    return render_template('login.html')

@app.route('/psw/<username>')
def psw(username):
    # estrarre i dati di <username>
    ### da fare
    dati_utente = {
        "Social": [
            {"nome_sito": "Facebook", "ip": "https://facebook.com", "utente": "mario_user", "psw": "psw123"},
            {"nome_sito": "Instagram", "ip": "https://instagram.com", "utente": "mario_ig", "psw": "igpsw"},
            {"nome_sito": "Facebook1", "ip": "https://facebook.com", "utente": "mario_user", "psw": "psw123"},
            {"nome_sito": "Instagram1", "ip": "https://instagram.com", "utente": "mario_ig", "psw": "igpsw"},
            {"nome_sito": "Facebook2", "ip": "https://facebook.com", "utente": "mario_user", "psw": "psw123"},
            {"nome_sito": "Instagram2", "ip": "https://instagram.com", "utente": "mario_ig", "psw": "igpsw"}
        ],
        "Banche": [
            {"nome_sito": "Intesa", "ip": "https://intesa.com", "utente": "mario_bank", "psw": "bankpsw"}
        ]
    }
    dati_utente = leggi_dati_utente(file_path="db.txt", username=username)
    ### da fare
    return render_template('psw.html', username=username, dati=dati_utente)

@app.route('/errore')
def errore():
    return render_template('erroreLogin.html')

@app.route('/aggiungi_modifica', methods=['POST'])
def aggiungi_modifica():
    # dati dal form
    username = request.form.get('username') or request.form.get('user')
    categoria = request.form.get('categoria')
    nome_sito = request.form.get('nome_sito')
    ip = request.form.get('ip')
    user = request.form.get('user')
    psw = request.form.get('psw')
    #
    DB_FILE="db.txt"
    # prova ad aggiungere il sito
    aggiunto = cripta_e_aggiungi_sito(DB_FILE, username, categoria, nome_sito, ip, user, psw)

    if not aggiunto:
        # se già esiste, modifica
        cripta_e_modifica(file_path=DB_FILE, username=username, nome_sito=nome_sito, categoria=categoria, ip=ip, user=user, password=psw)

    # renderizza di nuovo la pagina con dati aggiornati
    dati_utente = leggi_dati_utente(file_path=DB_FILE, username=username)
    return render_template('psw.html', username=username, dati=dati_utente)

@app.route('/elimina', methods=['POST'])
def elimina():
    # dati dal form
    username = request.form.get('username') or request.form.get('user')
    categoria = request.form.get('categoria')
    nome_sito = request.form.get('nome_sito')
    ip = request.form.get('ip')
    user = request.form.get('user')
    psw = request.form.get('psw')
    #
    DB_FILE="db.txt"
    # prova ad eliminare il sito
    eliminato = elimina_sito(file_path=DB_FILE, username=username, nome_sito=nome_sito)
    dati_utente = leggi_dati_utente(file_path=DB_FILE, username=username)
    return render_template('psw.html', username=username, dati=dati_utente)

if __name__ == '__main__':
    app.run(debug=True)
