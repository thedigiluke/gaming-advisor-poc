"""Synthetic public PlayStation catalog for the Free-version demo.

All descriptions and prices in this module are demo fixtures. This module
retrieves and filters catalog data only; it never scores or recommends games.
"""
from copy import deepcopy

GAMES = [
    {
        "game_id":"cat_001","title":"Horizon Forbidden West","platforms":["PS5","PS4"],
        "genres":["Action","Adventure"],"release_date":"2022-02-18",
        "developer":"Guerrilla Games","publisher":"Sony Interactive Entertainment","pegi":"16",
        "description":"Un'avventura open world in cui Aloy esplora un mondo dominato da macchine e nuove minacce.",
        "features":["Open world","Storia","Esplorazione"],"demo_price":{"standard_eur":39.99,"discount_percent":43}
    },
    {
        "game_id":"cat_002","title":"God of War Ragnarök","platforms":["PS5","PS4"],
        "genres":["Action","Adventure"],"release_date":"2022-11-09",
        "developer":"Santa Monica Studio","publisher":"Sony Interactive Entertainment","pegi":"18",
        "description":"Avventura cinematografica d'azione che segue Kratos e Atreus nei Nove Regni.",
        "features":["Storia","Combattimento","Avventura"],"demo_price":{"standard_eur":29.99,"discount_percent":57}
    },
    {
        "game_id":"cat_003","title":"Marvel's Spider-Man 2","platforms":["PS5"],
        "genres":["Action","Adventure"],"release_date":"2023-10-20",
        "developer":"Insomniac Games","publisher":"Sony Interactive Entertainment","pegi":"16",
        "description":"Avventura open world nei panni di Peter Parker e Miles Morales.",
        "features":["Open world","Supereroi","Storia"],"demo_price":{"standard_eur":49.99,"discount_percent":29}
    },
    {
        "game_id":"cat_004","title":"The Last of Us Part II Remastered","platforms":["PS5"],
        "genres":["Action","Adventure"],"release_date":"2024-01-19",
        "developer":"Naughty Dog","publisher":"Sony Interactive Entertainment","pegi":"18",
        "description":"Avventura narrativa in terza persona in un mondo post-apocalittico.",
        "features":["Storia","Stealth","Survival"],"demo_price":{"standard_eur":39.99,"discount_percent":33}
    },
    {
        "game_id":"cat_005","title":"Final Fantasy VII Rebirth","platforms":["PS5"],
        "genres":["RPG","Action"],"release_date":"2024-02-29",
        "developer":"Square Enix","publisher":"Square Enix","pegi":"16",
        "description":"Un grande viaggio RPG che prosegue la reinterpretazione di Final Fantasy VII.",
        "features":["RPG","Storia","Combattimento in tempo reale"],"demo_price":{"standard_eur":59.99,"discount_percent":25}
    },
    {
        "game_id":"cat_006","title":"The Witcher 3: Wild Hunt","platforms":["PS5","PS4"],
        "genres":["RPG","Action"],"release_date":"2015-05-18",
        "developer":"CD PROJEKT RED","publisher":"CD PROJEKT RED","pegi":"18",
        "description":"RPG open world con missioni ramificate, personaggi e scelte narrative.",
        "features":["Open world","RPG","Scelte narrative"],"demo_price":{"standard_eur":19.99,"discount_percent":60}
    },
    {
        "game_id":"cat_007","title":"Ghost of Tsushima Director's Cut","platforms":["PS5","PS4"],
        "genres":["Action","Adventure"],"release_date":"2021-08-20",
        "developer":"Sucker Punch Productions","publisher":"Sony Interactive Entertainment","pegi":"18",
        "description":"Avventura open world ambientata durante l'invasione mongola del Giappone.",
        "features":["Open world","Stealth","Combattimento"],"demo_price":{"standard_eur":39.99,"discount_percent":43}
    },
    {
        "game_id":"cat_008","title":"Baldur's Gate 3","platforms":["PS5"],
        "genres":["RPG"],"release_date":"2023-08-03",
        "developer":"Larian Studios","publisher":"Larian Studios","pegi":"18",
        "description":"RPG a turni con gruppo di personaggi, scelte e conseguenze narrative.",
        "features":["RPG","Turni","Scelte narrative"],"demo_price":{"standard_eur":69.99,"discount_percent":15}
    },
    {
        "game_id":"cat_009","title":"Kena: Bridge of Spirits","platforms":["PS5","PS4"],
        "genres":["Action","Adventure"],"release_date":"2021-09-21",
        "developer":"Ember Lab","publisher":"Ember Lab","pegi":"12",
        "description":"Avventura d'azione con esplorazione, enigmi e combattimenti.",
        "features":["Esplorazione","Enigmi","Combattimento"],"demo_price":{"standard_eur":19.99,"discount_percent":50}
    },
    {
        "game_id":"cat_010","title":"A Plague Tale: Requiem","platforms":["PS5"],
        "genres":["Adventure"],"release_date":"2022-10-18",
        "developer":"Asobo Studio","publisher":"Focus Entertainment","pegi":"18",
        "description":"Avventura narrativa con esplorazione, furtività e ambientazioni curate.",
        "features":["Storia","Stealth","Esplorazione"],"demo_price":{"standard_eur":29.99,"discount_percent":50}
    },
    {
        "game_id":"cat_011","title":"Uncharted: Legacy of Thieves Collection","platforms":["PS5"],
        "genres":["Action","Adventure"],"release_date":"2022-01-28",
        "developer":"Naughty Dog","publisher":"Sony Interactive Entertainment","pegi":"16",
        "description":"Due avventure cinematografiche con esplorazione, enigmi e azione.",
        "features":["Storia","Esplorazione","Avventura"],"demo_price":{"standard_eur":29.99,"discount_percent":40}
    },
    {
        "game_id":"cat_012","title":"Ratchet & Clank: Rift Apart","platforms":["PS5"],
        "genres":["Action","Platform"],"release_date":"2021-06-11",
        "developer":"Insomniac Games","publisher":"Sony Interactive Entertainment","pegi":"7",
        "description":"Avventura platform d'azione con viaggi tra dimensioni e armi creative.",
        "features":["Platform","Azione","Esplorazione"],"demo_price":{"standard_eur":39.99,"discount_percent":33}
    },
    {
        "game_id":"cat_013","title":"Returnal","platforms":["PS5"],
        "genres":["Action","Roguelike"],"release_date":"2021-04-30",
        "developer":"Housemarque","publisher":"Sony Interactive Entertainment","pegi":"16",
        "description":"Action roguelike fantascientifico con struttura a cicli e combattimenti impegnativi.",
        "features":["Roguelike","Fantascienza","Combattimento"],"demo_price":{"standard_eur":39.99,"discount_percent":50}
    },
    {
        "game_id":"cat_014","title":"Elden Ring","platforms":["PS5","PS4"],
        "genres":["RPG","Action"],"release_date":"2022-02-25",
        "developer":"FromSoftware","publisher":"Bandai Namco Entertainment","pegi":"16",
        "description":"RPG d'azione open world ambientato nell'Interregno.",
        "features":["Open world","RPG","Combattimento"],"demo_price":{"standard_eur":49.99,"discount_percent":38}
    },
    {
        "game_id":"cat_015","title":"Hogwarts Legacy","platforms":["PS5","PS4"],
        "genres":["RPG","Action"],"release_date":"2023-02-10",
        "developer":"Avalanche Software","publisher":"Warner Bros. Games","pegi":"12",
        "description":"RPG d'azione open world ambientato nel mondo magico di Hogwarts.",
        "features":["Open world","RPG","Esplorazione"],"demo_price":{"standard_eur":29.99,"discount_percent":57}
    },
    {
        "game_id":"cat_016","title":"Cyberpunk 2077","platforms":["PS5"],
        "genres":["RPG","Action"],"release_date":"2020-12-10",
        "developer":"CD PROJEKT RED","publisher":"CD PROJEKT RED","pegi":"18",
        "description":"RPG open world ambientato nella metropoli futuristica di Night City.",
        "features":["Open world","RPG","Fantascienza"],"demo_price":{"standard_eur":29.99,"discount_percent":50}
    },
    {
        "game_id":"cat_017","title":"Hellblade: Senua's Sacrifice","platforms":["PS5","PS4"],
        "genres":["Action","Adventure"],"release_date":"2017-08-08",
        "developer":"Ninja Theory","publisher":"Ninja Theory","pegi":"18",
        "description":"Esperienza narrativa d'azione che unisce combattimento ed esplorazione.",
        "features":["Storia","Atmosfera","Avventura"],"demo_price":{"standard_eur":19.99,"discount_percent":50}
    },
    {
        "game_id":"cat_018","title":"Sackboy: A Big Adventure","platforms":["PS5","PS4"],
        "genres":["Platform","Adventure"],"release_date":"2020-11-12",
        "developer":"Sumo Digital","publisher":"Sony Interactive Entertainment","pegi":"7",
        "description":"Avventura platform 3D accessibile, giocabile anche in cooperativa.",
        "features":["Platform","Cooperativa","Avventura"],"demo_price":{"standard_eur":29.99,"discount_percent":40}
    },
    {
        "game_id":"cat_019","title":"Final Fantasy XVI","platforms":["PS5"],
        "genres":["RPG","Action"],"release_date":"2023-06-22",
        "developer":"Square Enix","publisher":"Square Enix","pegi":"18",
        "description":"RPG d'azione fantasy con combattimenti in tempo reale e storia cinematografica.",
        "features":["RPG","Storia","Combattimento"],"demo_price":{"standard_eur":39.99,"discount_percent":43}
    },
    {
        "game_id":"cat_020","title":"A Plague Tale: Innocence","platforms":["PS5","PS4"],
        "genres":["Adventure"],"release_date":"2019-05-14",
        "developer":"Asobo Studio","publisher":"Focus Entertainment","pegi":"18",
        "description":"Avventura narrativa che combina furtività, enigmi ed esplorazione.",
        "features":["Storia","Stealth","Enigmi"],"demo_price":{"standard_eur":19.99,"discount_percent":50}
    }
]

def _public_record(game: dict) -> dict:
    item = deepcopy(game)
    demo_price = item.pop("demo_price")
    item["price_example"] = {
        "currency": "EUR",
        "standard_price": demo_price["standard_eur"],
        "discount_percent": demo_price["discount_percent"],
        "is_synthetic": True,
        "label": "Prezzo dimostrativo, non verificato sul PlayStation Store",
    }
    item["data_status"] = "synthetic_fixture"
    return item

def search_catalog_games(query: str | None = None, platform: str | None = None,
                         genre: str | None = None, release_year: int | None = None,
                         limit: int = 50) -> dict:
    rows = GAMES
    if query:
        q = query.strip().casefold()
        rows = [g for g in rows if q in g["title"].casefold()
                or q in g["description"].casefold()
                or q in g["developer"].casefold()
                or q in g["publisher"].casefold()]
    if platform:
        rows = [g for g in rows if platform.upper() in g["platforms"]]
    if genre:
        rows = [g for g in rows if genre.casefold() in [x.casefold() for x in g["genres"]]]
    if release_year:
        rows = [g for g in rows if int(g["release_date"][:4]) == release_year]
    rows = sorted(rows, key=lambda g: g["title"].casefold())
    return {
        "items": [_public_record(g) for g in rows[:limit]],
        "total": len(rows),
        "data_status": "synthetic_fixture",
        "filters": {"query": query, "platform": platform, "genre": genre, "release_year": release_year},
        "important_note": "Catalogo e prezzi sono dati sintetici per la demo; non sono informazioni live del PlayStation Store.",
    }

def get_catalog_game_details(game_id: str) -> dict | None:
    game = next((g for g in GAMES if g["game_id"] == game_id), None)
    return _public_record(game) if game else None
