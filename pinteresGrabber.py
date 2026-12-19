import hashlib
import json
import os
from time import sleep

import requests
from pinterest_downloader import Pinterest

p = Pinterest()
board_url_arr = [
    url.strip() for url in os.environ.get("BOARD_URLS", "").split(",") if url.strip()
]
karakeep_url = os.environ.get("KARAKEEP_URL", "")
karakeep_key = os.environ.get("KARAKEEP_KEY", "")

if not board_url_arr:
    raise SystemExit("BOARD_URLS environment variable is not set")
if not karakeep_url:
    raise SystemExit("KARAKEEP_URL environment variable is not set")
if not karakeep_key:
    raise SystemExit("KARAKEEP_KEY environment variable is not set")


# START DEF getAllPins
def getAllPins(boardUrl):
    all_pins = []
    bookmark = None
    while True:
        result = p.get_board_pins(boardUrl, page_size=25, bookmark=bookmark)
        if not result["ok"]:
            print("Error:", result.get("error"))
            break

        all_pins.extend(result["pins"])
        bookmark = result.get("bookmark")
        print(result.keys())
        print(result)

        if not bookmark:
            break
        sleep(1)

    return all_pins


# END DEF getAllPins
# START DEF parsePins
def parsePins(pins):
    allPinImgLink = []
    for pin in pins:
        if pin.get("images"):
            if pin["images"].get("736x"):
                allPinImgLink.append(pin["images"]["736x"]["url"])
            if pin["images"].get("564x"):
                allPinImgLink.append(pin["images"]["564x"]["url"])
    return allPinImgLink


# END DEF parsePins
# START DEF getAllKarakeep
def getAllKarakeep(karakeepUrl, karakeepKey):
    headers = {"Authorization": f"Bearer {karakeepKey}"}
    allBookmarks = []
    cursor = None
    while True:
        params = {"limit": 100}
        if cursor:
            params["cursor"] = cursor
        response = requests.get(
            f"{karakeepUrl}/bookmarks", headers=headers, params=params
        )
        response.raise_for_status()
        data = response.json()
        allBookmarks.extend(data["bookmarks"])
        cursor = data.get("nextCursor")
        if not cursor:
            return allBookmarks
            break


# END DEF getAllKarakeep
# START DEF parseBookmarks
def parseBookmarks(bookmarks):
    allTitles = []
    for bookmark in bookmarks:
        allTitles.append(bookmark["title"])
    return allTitles


# END DEF parseBookmarks
# START DEF comparePinKara
def comparePinKara(pin, titles):
    toAdd = []
    for link in pin:
        h = hashlib.new("sha256")
        h.update(link.encode())
        digested = h.hexdigest()
        if not digested in titles:
            toAdd.append({"url": link, "hash": digested})
    return toAdd


# END DEF comparePinKara
# START DEF addKaraMark
def addKaraMark(taArray, karakeepKey, karakeepUrl, tagName):
    headers = {"Authorization": f"Bearer {karakeepKey}"}
    json_headers = {**headers, "Content-Type": "application/json"}
    results = []

    for element in taArray:
        url = element["url"]
        hash_ = element["hash"]

        note = {
            "type": "link",
            "url": url,
            "title": hash_,
        }
        r = requests.post(
            f"{karakeepUrl}/bookmarks",
            headers=json_headers,
            json=note,
            timeout=30,
        )
        r.raise_for_status()
        bookmark_id = r.json()["id"]
        print(f"Bookmarked: {bookmark_id} — {url}")

        tag_payload = {
            "tags": [
                {"tagName": tagName, "attachedBy": "human"},
            ]
        }
        r2 = requests.post(
            f"{karakeepUrl}/bookmarks/{bookmark_id}/tags",
            headers=json_headers,
            json=tag_payload,
            timeout=30,
        )
        r2.raise_for_status()
        print(f"  Tag '{tagName}' attached to {bookmark_id}")

        results.append(
            {
                "hash": hash_,
                "bookmark_id": bookmark_id,
                "url": url,
                "tag": tagName,
            }
        )

        sleep(0.5)

    return results


# START DEF main
def main(karakeepURLMAIN, karakeepKEYMAIN, boardURLMAIN):
    bookmarksKara = getAllKarakeep(karakeepURLMAIN, karakeepKEYMAIN)
    titlesKara = parseBookmarks(bookmarksKara)
    allPinsPin = getAllPins(boardURLMAIN)
    allPinLinkPin = parsePins(allPinsPin)
    print(f"allPin: {len(allPinsPin)}, allLink: {len(allPinLinkPin)}")
    toAdd = comparePinKara(allPinLinkPin, titlesKara)
    print(len(toAdd))
    tagName = f"pinterest{boardURLMAIN.split('/')[4]}"
    print(tagName)
    addKaraMark(
        toAdd, karakeepKey=karakeepKEYMAIN, karakeepUrl=karakeepURLMAIN, tagName=tagName
    )


# END DEF main

if __name__ == "__main__":
    for board_url in board_url_arr:
        print(board_url)
        main(karakeep_url, karakeep_key, board_url)
