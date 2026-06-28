from database.DB_connect import DBConnect
from model.arco import Arco


from model.artist import Artist


class DAO():
    def __init__(self):
        pass

    @staticmethod
    def getAllNations():
        conn = DBConnect.get_connection()
        results = []
        cursor = conn.cursor(dictionary=True)
        query = """select distinct c.Country 
                    from customer c 
                    order by c.Country  """
        cursor.execute(query)
        for row in cursor:
            results.append(row['Country'])
        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getAllArtists(country):
        conn = DBConnect.get_connection()
        results = []
        cursor = conn.cursor(dictionary=True)
        query = """select distinct a.*
                    from artist a 
                    join album a2 on a.ArtistId = a2.ArtistId 
                    join track t on t.AlbumId = a2.AlbumId 
                    join invoiceline i on i.TrackId = t.TrackId 
                    join invoice i2 on i.InvoiceId = i2.InvoiceId 
                    join customer c on c.CustomerId = i2.CustomerId 
                    where c.Country = %s
                    order by a.Name   """
        cursor.execute(query, (country,))
        for row in cursor:
            results.append(Artist(**row))
        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getAllEdges(country, idMapA):
        conn = DBConnect.get_connection()
        results = []
        cursor = conn.cursor(dictionary=True)
        query = """with acquisti as (select a.ArtistId idA, i2.InvoiceId fattura, c.CustomerId cliente
                    from artist a 
                    join album a2 on a.ArtistId = a2.ArtistId 
                    join track t on t.AlbumId = a2.AlbumId 
                    join invoiceline i on i.TrackId = t.TrackId 
                    join invoice i2 on i.InvoiceId = i2.InvoiceId 
                    join customer c on c.CustomerId = i2.CustomerId 
                    where c.Country = %s
                    group by a.ArtistId , i2.InvoiceId , c.CustomerId )
                    select a.idA id1, a2.ida id2, count(*) as peso
                    from acquisti a
                    join acquisti a2 on a.fattura = a2.fattura 
                    where a.ida < a2.ida 
                    group by a.ida , a2.ida 
                    order by peso desc
                    """
        cursor.execute(query, (country,))
        for row in cursor:
            results.append(Arco(idMapA[row['id1']], idMapA[row['id2']], row['peso']))
        cursor.close()
        conn.close()
        return results