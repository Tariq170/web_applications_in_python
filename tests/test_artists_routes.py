from lib.artist_repository import ArtistRepository
from lib.artist import Artist

"""
GET/artists which will return a list of all artist names
"""

def test_get_artists(db_connection, web_client):
    db_connection.seed("seeds/record_store.sql")
    repository = ArtistRepository(db_connection)

    assert repository.all() == [
        Artist(1, "Pixies", "Rock"),
        Artist(2, "ABBA", "Pop"),
        Artist(3, "Taylor Swift", "Pop"),
        Artist(4, "Nina Simone", "Jazz")
    ]