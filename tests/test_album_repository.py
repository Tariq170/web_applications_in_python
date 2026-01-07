from lib.album import Album
from lib.album_repository import AlbumRepository

'''
when all is called iget all albums from thr table
'''


def test_all(db_connection):
    db_connection.seed("seeds/record_store.sql")
    repository = AlbumRepository(db_connection)
    assert repository.all() == [Album(1, "Psychodrama", 2019, 1)]




    """
    when create is called i create album in databse and can it back with all
    """

def test_create(db_connection):
    db_connection.seed("seeds/record_store.sql")
    repository = AlbumRepository(db_connection)
    album = Album(None, "Test", 2012, 2)
    repository.create(album)
    assert repository.all() == [
    Album(1, "Psychodrama", 2019, 1),
    Album(2, "Test", 2012, 2)]