from lib.artist import Artist

def test_constructs():
    artist = Artist(1, "Pixies", "Rock")
    assert artist.id == 1
    assert artist.artist_name == "Pixies"
    assert artist.genre == "Rock"