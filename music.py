from flask import Flask, render_template_string

app = Flask(__name__)

# --- Sabit playlistler ---
playlists = {
    "Keyifliyken": [
        {"isim": "Playlist 1", "link": "https://open.spotify.com/playlist/0pNISUo6NbtnpBD13jRtQb?si=7f196b5a5de14a3d"},
        {"isim": "Playlist 2", "link": "https://open.spotify.com/playlist/7aifw1EP9vBKTMs7y83d2a?si=d8947c64cd924c36"},
        {"isim": "Playlist 3", "link": "https://open.spotify.com/playlist/42S18iNKlg1DgKnik1fIhm?si=d8f71ce5cb6249c8"},
        {"isim": "Playlist 4", "link": "https://open.spotify.com/playlist/0afVwDkSWvx6agRnzIyFUj?si=a14d73bca979420a"}
    ],
    "Overthinklerken": [
        {"isim": "Playlist 1", "link": "https://open.spotify.com/playlist/5EHHyLHAOmcdAQAWqTgOYn?si=67df6ab2859c4ec3"},
        {"isim": "Playlist 2", "link": "https://open.spotify.com/playlist/5mLIo3cu4cJRcdjzfMpQZt?si=b399845504e44a93"},
        {"isim": "Playlist 3", "link": "https://open.spotify.com/playlist/7CrEd1vd7XhL4Lvcm1tPh7?si=d768f1d80f5e452e"},
        {"isim": "Playlist 4", "link": "https://open.spotify.com/playlist/5CAW2taqwpqfCNkoLnMau7?si=51bee55859524b60"}
    ],
    "Piyasasal": [
        {"isim": "Playlist 1", "link": "https://open.spotify.com/playlist/1Dem88cuuMI0tJSzoOIGcJ?si=e2d101418f694b6e"},
        {"isim": "Playlist 2", "link": "https://open.spotify.com/playlist/2CPGzGp2J41F2SfNq0uP7j?si=78b6bd152f3d44d6"},
        {"isim": "Playlist 3", "link": "https://open.spotify.com/playlist/57Xhyovjkx9s3lcAoC1irz?si=15c2d2b3fe804a4b"},
        {"isim": "Playlist 4", "link": "https://open.spotify.com/playlist/6zkVJYil3dItPdHJlz3vmi?si=6a9fecf4907946bf"}
    ],
    "Temizlik Sırasında": [
        {"isim": "Playlist 1", "link": "https://open.spotify.com/playlist/46EyhZ0BbtbSk7XNUqSrzZ?si=b5de225791734db7"},
        {"isim": "Playlist 2", "link": "https://open.spotify.com/playlist/79ZxSWdJGjTfwn42K03SHF?si=d0734559558047c8"},
        {"isim": "Playlist 3", "link": "https://open.spotify.com/playlist/7iGUtiUCTg07KDdMH414Ph?si=4074e2c88ca14c4b"},
        {"isim": "Playlist 4", "link": "https://open.spotify.com/playlist/7MD2bDvYXPLXybKTrOTxO5?si=7d6254fcbc4847d1"}
    ],
    "Hırslanırken": [
        {"isim": "Playlist 1", "link": "https://open.spotify.com/playlist/4UC1avNo4KG8JswC3ost6W?si=78347527ec47407c"},
        {"isim": "Playlist 2", "link": "https://open.spotify.com/playlist/5O5SmrleNv2y9qkx2JgDDs?si=a360af9d911f4080"},
        {"isim": "Playlist 3", "link": "https://open.spotify.com/playlist/5phmXIgV2yHawceEgAjrRP?si=5e49aa3361014aa4"},
        {"isim": "Playlist 4", "link": "https://open.spotify.com/playlist/2tqTKMxbGBFZCIWme8Ofdc?si=793fd4b703734aaa"}
    ]
}

# --- HTML template ---
html_template = """
<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <title>Mood Playlist App</title>
    <style>
        body { 
            background-color: #2E2E2E; 
            color: #87CEFA; 
            font-family: Arial, sans-serif; 
            text-align: center;
        }
        h1 { margin-top: 20px; }
        .mood-button {
            background-color: #555555;
            color: #000080;
            border: none;
            padding: 10px 20px;
            margin: 5px;
            font-size: 16px;
            font-weight: bold;
            cursor: pointer;
        }
        .mood-button:hover {
            background-color: #777777;
        }
        .playlist {
            margin: 10px 0;
        }
        .playlist a {
            color: #FFFFFF;
            text-decoration: none;
            font-weight: bold;
        }
        .playlist a:hover {
            color: #87CEFA;
        }
    </style>
</head>
<body>
    <h1>Bugün nasıl hissediyorsun?</h1>
    {% for mood in playlists.keys() %}
        <form method="get" action="/{{ mood }}">
            <button class="mood-button">{{ mood }}</button>
        </form>
    {% endfor %}
    <div>
        {% if selected %}
            <h2>{{ selected }} Playlistleri:</h2>
            {% for pl in playlists[selected] %}
                <div class="playlist">
                    <a href="{{ pl.link }}" target="_blank">{{ pl.isim }}</a>
                </div>
            {% endfor %}
        {% endif %}
    </div>
</body>
</html>
"""

# --- Flask routes ---
@app.route("/")
def index():
    return render_template_string(html_template, playlists=playlists, selected=None)

@app.route("/<mood>")
def show_mood(mood):
    if mood in playlists:
        return render_template_string(html_template, playlists=playlists, selected=mood)
    return "Mood bulunamadı", 404

# --- Run server ---
if __name__ == "__main__":
    app.run(debug=True)
