from database.DB_connect import DBConnect
from model.stazioni import Stazione
from model.tratte import Tratta

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def get_stazioni():
        connessione = DBConnect.get_connection()
        risultato = {}

        if connessione is None:
            print('errore nella connessione al database')
            return None

        cursor = connessione.cursor(dictionary=True)                # per ciascuna riga del database crea un dizionario[attributo] = istanza
        query ='''SELECT id, nome, localita  FROM stazione'''
        try:
            cursor.execute(query)
            for row in cursor:                                      # per ciascun dizionario creato prendiamo le istanze salvate
                stazione = Stazione(id=row['id'],                   # e le riassociamo agli stessi attributi, stavolta appartenenti
                                    nome=row['nome'],               # all'oggetto della classe
                                    localita=row['localita'])
                risultato[row['id']] = stazione
        except:
            print('errore di esecuzione della query :(')

        finally:
            cursor.close()
            connessione.close()
        return risultato



    @staticmethod
    def get_tratte():
        connessione = DBConnect.get_connection()
        risultato = {}

        if connessione is None:
            print('errore nella connessione al database')
            return None

        cursor = connessione.cursor(dictionary=True)
        query = '''SELECT id, id_stazione1, id_stazione2, anno FROM tratta'''
        try:
            cursor.execute(query)
            for row in cursor:
                tratta = Tratta(id=row['id'],
                                id_stazione1=row['id_stazione1'],
                                id_stazione2=row['id_stazione2'],
                                anno=row['anno'])
                risultato[row['id']] = tratta
        except:
            print('errore di esecuzione della query :(')

        finally:
            cursor.close()
            connessione.close()
        return risultato


