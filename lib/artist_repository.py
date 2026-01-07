from lib.artist import Artist

class ArtistRepository:
    def __init__(self, connection):
        self._connection = connection

    def all(self):
        rows = self._connection.execute("SELECT id, artist_name, genre FROM artists ORDER by id")
        return [Artist(row["id"], row["artist_name"], row["genre"]) for row in rows]    