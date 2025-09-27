import base64

def cripta_stringa(s: str) -> str:
    return base64.b64encode(s.encode('utf-8')).decode('utf-8')
def decripta_stringa(s: str) -> str:
    return base64.b64decode(s.encode('utf-8')).decode('utf-8')

def cripta_e_aggiungi(stringa,file='users.txt'):
    """
    Cripta una stringa e la aggiunge in fondo al file users.txt
    """
    # Codifica in Base64
    encoded = base64.b64encode(stringa.encode('utf-8')).decode('utf-8')
    with open(file, 'a') as f:
        f.write(encoded + '\n')

def leggi_e_decripta(file='users.txt'):
    """
    Legge il file users.txt e restituisce una lista delle stringhe decriptate
    """
    try:
        with open(file, 'r') as f:
            lines = [line.strip() for line in f.readlines()]
        # Decodifica ogni riga Base64
        decoded_lines = [base64.b64decode(line.encode('utf-8')).decode('utf-8') for line in lines if line.strip() != '']
        return decoded_lines
    except FileNotFoundError:
        return []

def leggi_dati_utente(file_path="db.txt", username="Cosimo"):
    """
    Legge il file criptato con righe:
    <username>-<categoria>-<nome>-<ip>-<user>-<password>
    e ritorna un dizionario del tipo:
    {
       'categoria1': [
            {'nome_sito': ..., 'ip': ..., 'utente': ..., 'psw': ...},
            ...
       ],
       'categoria2': [...]
    }
    """
    dati_utente = {}
    #
    try:
        lines=leggi_e_decripta(file=file_path)
        for line in lines:
            line = line.strip()
            if not line:
                continue
            parts = line.split('-')
            if len(parts) < 6:
                continue  # riga malformata
            # estrazione campi
            user_line, categoria, nome, ip, user, password = parts[:6]
            if user_line != username:
                continue  # ignora altri utenti
            # se la categoria non esiste ancora nel dict, crea lista
            if categoria not in dati_utente:
                dati_utente[categoria] = []
            dati_utente[categoria].append({
                'nome_sito': nome,
                'ip': ip,
                'utente': user,
                'psw': password
            })
    except FileNotFoundError:
        pass  # file inesistente = dizionario vuoto
    #
    return dati_utente

def cripta_e_aggiungi_sito(file_path, username, categoria, nome_sito, ip, user, password):
    """
    Aggiunge una riga criptata nel file se la coppia username-nome_sito non esiste già.
    """
    # Legge le righe già presenti e le decripta
    try:
        lines = leggi_e_decripta(file=file_path)
    except FileNotFoundError:
        lines = []
    # Controlla se esiste già la coppia username-nome_sito
    for line in lines:
        parts = line.split('-')
        if len(parts) >= 3:
            if parts[0] == username and parts[2] == nome_sito:
                # già presente
                return False
    # Aggiunge nuova riga
    new_line = f"{username}-{categoria}-{nome_sito}-{ip}-{user}-{password}"
    encoded_line = cripta_stringa(new_line)
    with open(file_path, 'a') as f:
        f.write(encoded_line + '\n')
    return True

def cripta_e_modifica(file_path, username, nome_sito, categoria=None, ip=None, user=None, password=None):
    """
    Trova la coppia username-nome_sito e modifica gli altri campi.
    """
    try:
        with open(file_path, 'r') as f:
            lines = [line.strip() for line in f.readlines() if line.strip()]
    except FileNotFoundError:
        return False
    #
    decoded_lines = [decripta_stringa(line) for line in lines]
    modified = False
    new_decoded = []
    #
    for line in decoded_lines:
        parts = line.split('-')
        if len(parts) >= 6 and parts[0] == username and parts[2] == nome_sito:
            # aggiorna con i nuovi valori se forniti
            parts[1] = categoria if categoria is not None else parts[1]
            parts[3] = ip if ip is not None else parts[3]
            parts[4] = user if user is not None else parts[4]
            parts[5] = password if password is not None else parts[5]
            modified = True
        new_decoded.append('-'.join(parts))
    #
    if modified:
        # riscrivi tutto criptato
        with open(file_path, 'w') as f:
            for line in new_decoded:
                f.write(cripta_stringa(line) + '\n')
    return modified
def elimina_sito(file_path, username, nome_sito):
    """
    Elimina la riga che corrisponde alla coppia username-nome_sito.
    """
    try:
        with open(file_path, 'r') as f:
            lines = [line.strip() for line in f.readlines() if line.strip()]
    except FileNotFoundError:
        return False

    decoded_lines = [decripta_stringa(line) for line in lines]
    new_decoded = []
    deleted = False

    for line in decoded_lines:
        parts = line.split('-')
        if len(parts) >= 6 and parts[0] == username and parts[2] == nome_sito:
            deleted = True
            continue  # non aggiungere questa riga
        new_decoded.append(line)

    if deleted:
        with open(file_path, 'w') as f:
            for line in new_decoded:
                f.write(cripta_stringa(line) + '\n')
    return deleted