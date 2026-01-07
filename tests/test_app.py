"""
when i call GET/albums i get a list of albums back
"""

def test_get_albums(db_connection, web_client):
    db_connection.seed("seeds/record_store.sql")
    response = web_client.get("/albums")
    assert response.status_code == 200
    assert response.data.decode('utf-8') == "" \
        "Album(1, Psychodrama, 2019, 1)"








'''
when called POST/albums with all info teh album is now in the GET/albums
'''

def test_post_albums(db_connection, web_client):
    db_connection.seed("seeds/record_store.sql")
    post_response = web_client.post("/albums", data={
        'title': "The Boy Who Played the Harp",
        'release_year': '2025',
        'artist_id': '1'
    })
    assert post_response.status_code == 200
    assert post_response.data.decode('utf-8') == ""

    get_response = web_client.get("/albums")
    assert get_response.status.code == 200
    assert get_response.data.decode('utf-8') == "" \
        "Album(1, Psychodrama, 2019, 1)\n" \
        "Album(2, The Boy Who Played the Harp, 2025, 1)"



"""
no data given
"""

def test_post_albums_with_no_data(db_connection, web_client):
    db_connection.seed("seeds/record_store.sql")
    post_response = web_client.post("/albums")
    assert post_response.status_code == 400
    assert post_response.data.decode('utf-8') == "" \
        "You need to submit a title. release_year amd artist_id"