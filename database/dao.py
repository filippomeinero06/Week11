from database.DB_connect import DBConnect
from model.author import Author
from model.collaboration import Collaboration


class Dao:
    @staticmethod
    def read_all_authors():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """SELECT *
                    FROM authors""" # ORDER BY author_id
        cursor.execute(query)

        result = []
        for row in cursor:
            author = Author(**row)  # Author(row["author_id"], row["name"])
            result.append(author)

        return result

    @staticmethod
    def read_all_collaborations(dizionario_autori):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """SELECT a1.author_id AS id1, a2.author_id AS id2, COUNT(*) AS p
                    FROM authorship a1, authorship a2 
                    WHERE a1.publication_id = a2.publication_id AND a1.author_id < a2.author_id 
                    GROUP BY id1, id2 """
        cursor.execute(query)

        result = []
        for row in cursor:
            autore1 = dizionario_autori[row["id1"]]
            autore2 = dizionario_autori[row["id2"]]
            collaboration = Collaboration(autore1, autore2, row["p"])
            result.append(collaboration)

        return result

    @staticmethod
    def read_all_authorships():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """SELECT publication_id, author_id
                        FROM authorship"""  # ORDER BY author_id
        cursor.execute(query)

        result = []
        for row in cursor:
            result.append(row)

        return result