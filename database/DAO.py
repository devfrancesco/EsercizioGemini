from database.DB_connect import DBConnect
from model.arco import Arco
from model.track import Track


class DAO():
    def __init__(self):
        pass

    @staticmethod
    def getAllGenre():
        conn = DBConnect.get_connection()
        results = []
        cursor = conn.cursor(dictionary=True)
        query = """select g.Name 
                from genre g 
                order by g.Name  """
        cursor.execute(query)
        for row in cursor:
            results.append(row['Name'])
        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getAllTracks(g):
        conn = DBConnect.get_connection()
        results = []
        cursor = conn.cursor(dictionary=True)
        query = """select t.*
                from track t , genre g 
                where g.GenreId = t.GenreId 
                and g.Name = %s  """
        cursor.execute(query, (g,))
        for row in cursor:
            results.append(Track(**row))
        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getAllEdges(g, idMapT):
        conn = DBConnect.get_connection()
        results = []
        cursor = conn.cursor(dictionary=True)
        query = """with durata as (
                        select t.TrackId as id, t.MediaTypeId as type, t.Milliseconds as tempo
                        from track t , genre g 
                        where t.GenreId = g.GenreId 
                        and g.Name = %s
                    )
                    select d.id as id1, d2.id as id2, abs(d.tempo - d2.tempo ) as peso
                    from durata d
                    join durata d2 on d.`type` = d2.`type` 
                    and d.id > d2.id   """
        cursor.execute(query, (g,))
        for row in cursor:
            results.append(Arco(idMapT[row['id1']], idMapT[row['id2']], row['peso']))
        cursor.close()
        conn.close()
        return results