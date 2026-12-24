import json

def serialize(collection: dict, owned: bool = False):
    for i, item in enumerate(collection):
        collection[i] = {
            "id": collection[i][0],
            "google_volume_id": collection[i][1],
            "isbn13": collection[i][2],
            "isbn10": collection[i][3],
            "title": collection[i][4],
            "subtitle": collection[i][5],
            "authors": json.loads(collection[i][6]) if collection[i][6] else [],
            "publisher": collection[i][7],
            "published_date": collection[i][8],
            "description": collection[i][9],
            "page_count": collection[i][10],
            "language": collection[i][11],
            "categories": json.loads(collection[i][12]) if collection[i][12] else [],
            "cover_url": collection[i][13],
            "preview_url": collection[i][14],
            "source": collection[i][15],
        }
        if owned:
            collection[i]["owned"] = True
    return collection