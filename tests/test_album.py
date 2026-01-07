from lib.album import Album


"""
constructs with id, title releasdwey yer and artist id
"""


def test_constructs():
    album = Album(1, "Test", 2012, 2)
    assert album.id == 1
    assert album.title == "Test"
    assert album.release_year == 2012
    assert album.artist_id == 2


"""
albums with sme ontent re equal 
"""    

def test_compares():
    album_1 = Album(1, "Test", 2012, 2)
    album_2 = Album(1, "Test", 2012, 2)
    assert album_1 == album_2



"""
albums can be represneted as strings
"""


def test_turn_to_string():
    album = Album(1, "Test", 2012, 2)
    assert str(album) == "Album(1, Test, 2012, 2)"