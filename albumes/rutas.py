from flask import Blueprint, render_template

album_bp = Blueprint('album', __name__)


albums = [{
        "ID": 0,
        "nombre": "Die Lit",
        "ano": 2018,
        "posicion_billboard": "#3",
        "tracks": 19,
        "estilo": "Hip-hop dinámico con beats variados",
        "img": "img/DIELIT.jpg"
    }, 
    {
        "ID": 1,
        "nombre": "Whole Lotta Red",
        "ano": 2020,
        "posicion_billboard": "#1",
        "tracks": 24,
        "estilo": "Trap vampírico, baby voice distintiva",
        "img": "img/WLR.jpeg"
    },
    {
        "ID": 2,
        "nombre": "Music",
        "ano": 2025,
        "posicion_billboard": "#1",
        "tracks": 30,
        "estilo": "Southern trap, vocal más profunda",
        "img": "img/MUSIC.jpeg"
    }
]


@album_bp.route('/albumes/<int:id_album>')
def get_albumes(id_album):
    album = get_album_by_id(id_album)
    return render_template('albumes.html', 
                           id=id_album, 
                           album=album)



def get_album_by_id(id_album):
    for album in albums:
        if album["ID"] == id_album:
            return album


