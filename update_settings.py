import os
import json


valid_cardbacks = ["Cardback", "Space_Marines_Cardback", "Necrons_Cardback", "Chaos_Cardback", "Tyranids_Cardback",
                   "Orks_Cardback", "Astra_Militarum_Cardback", "Dark_Eldar_Cardback",
                   "Eldar_Cardback", "Tau_Cardback"]
valid_backgrounds = ["Imperial Aquila", "Heldrakes", "Box Art", "Death Guard", "Necrons Awakening",
                     "Chaos v Orks", "Tyranids v Tau"]


def convert_settings_text_file_to_json(username):
    if not os.path.exists(os.path.join(os.getcwd(), "user_preferences_storage/")):
        os.mkdir(os.path.join(os.getcwd(), "user_preferences_storage/"))
    cwd = os.getcwd()
    settings_file_txt = os.path.join(cwd, "user_preferences_storage/" + username + ".txt")
    zoom = "1.0"
    volume = "1.0"
    cardback = "Default"
    background = "Default"
    choices_box_h = "-1"
    choices_box_v = "-1"
    info_box_h = "-1"
    info_box_v = "-1"
    if os.path.exists(settings_file_txt):
        with open(settings_file_txt, "r") as f:
            contents = f.read()
            content_split = contents.split(sep="\n")
            while len(content_split) < 7:
                content_split.append("-1")
            zoom = content_split[0]
            cardback = content_split[1]
            background = content_split[2]
            choices_box_h = content_split[3]
            choices_box_v = content_split[4]
            info_box_h = content_split[5]
            info_box_v = content_split[6]
    json_dict_settings_data = {"zoom": zoom, "volume": volume, "cardback": cardback, "background": background,
                               "choices_box_h": choices_box_h, "choices_box_v": choices_box_v,
                               "info_box_h": info_box_h, "info_box_v": info_box_v}
    settings_file_json = os.path.join(cwd, "user_preferences_storage/" + username + ".json")
    with open(settings_file_json, "w") as f:
        json.dump(json_dict_settings_data, f)


def get_user_settings(username):
    if not os.path.exists(os.path.join(os.getcwd(), "user_preferences_storage/")):
        os.mkdir(os.path.join(os.getcwd(), "user_preferences_storage/"))
    settings_file_json = os.path.join(os.getcwd(), "user_preferences_storage/" + username + ".json")
    if not os.path.exists(settings_file_json):
        create_default_settings_file(username)
    with open(settings_file_json) as json_file:
        data = json.load(json_file)
    if "deck_import_servers" not in data or not isinstance(data.get("deck_import_servers"), list):
        data["deck_import_servers"] = []
    return data


def create_default_settings_file(username):
    if not os.path.exists(os.path.join(os.getcwd(), "user_preferences_storage/")):
        os.mkdir(os.path.join(os.getcwd(), "user_preferences_storage/"))
    json_dict_settings_data = {"zoom": "1.0", "volume": "1.0", "cardback": "Cardback", "background": "Imperial Aquila",
                               "choices_box_h": "-1", "choices_box_v": "-1",
                               "info_box_h": "-1", "info_box_v": "-1",
                               "deck_import_servers": []}
    settings_file_json = os.path.join(os.getcwd(), "user_preferences_storage/" + username + ".json")
    with open(settings_file_json, "w") as f:
        json.dump(json_dict_settings_data, f)


def normalize_deck_import_server_url(url):
    if not url:
        return None
    url = str(url).strip()
    if not (url.startswith("http://") or url.startswith("https://")):
        return None
    if not url.endswith("/"):
        url = url + "/"
    return url


def get_deck_import_servers(username):
    """Return this account's private custom deck-import servers (not shared across users)."""
    if not username:
        return []
    data = get_user_settings(username)
    servers = data.get("deck_import_servers", [])
    if not isinstance(servers, list):
        return []
    cleaned = []
    for server in servers:
        if not isinstance(server, dict):
            continue
        label = str(server.get("label", "")).strip()
        url = normalize_deck_import_server_url(server.get("url", ""))
        if label and url:
            cleaned.append({"label": label, "url": url})
    return cleaned


def add_deck_import_server(username, label, url):
    """Add or update a custom deck-import server for a single user account."""
    if not username:
        return {"ok": False, "message": "You must be logged in to add a server.", "servers": []}
    label = str(label or "").strip()
    url = normalize_deck_import_server_url(url)
    if not label:
        return {"ok": False, "message": "Display name is required.", "servers": get_deck_import_servers(username)}
    if not url:
        return {
            "ok": False,
            "message": "Server URL must start with http:// or https://",
            "servers": get_deck_import_servers(username),
        }

    default_url = "http://conquestdb.com/api/iridial/"
    if url == default_url:
        return {
            "ok": False,
            "message": "That server is already available as the default.",
            "servers": get_deck_import_servers(username),
        }

    data = get_user_settings(username)
    servers = data.get("deck_import_servers", [])
    if not isinstance(servers, list):
        servers = []

    updated = []
    replaced = False
    for server in servers:
        if not isinstance(server, dict):
            continue
        existing_url = normalize_deck_import_server_url(server.get("url", ""))
        if existing_url == url:
            updated.append({"label": label, "url": url})
            replaced = True
        elif existing_url:
            existing_label = str(server.get("label", "")).strip() or existing_url
            updated.append({"label": existing_label, "url": existing_url})
    if not replaced:
        updated.append({"label": label, "url": url})

    data["deck_import_servers"] = updated
    settings_file = os.path.join(os.getcwd(), "user_preferences_storage/" + username + ".json")
    with open(settings_file, "w") as json_file:
        json.dump(data, json_file)

    return {"ok": True, "message": "Server saved to your account.", "servers": updated, "url": url}


def _write_deck_import_servers(username, servers):
    data = get_user_settings(username)
    data["deck_import_servers"] = servers
    settings_file = os.path.join(os.getcwd(), "user_preferences_storage/" + username + ".json")
    with open(settings_file, "w") as json_file:
        json.dump(data, json_file)


def update_deck_import_server(username, original_url, label, url):
    """Edit an existing private deck-import server for one account."""
    if not username:
        return {"ok": False, "message": "You must be logged in to edit a server.", "servers": []}

    original_url = normalize_deck_import_server_url(original_url)
    label = str(label or "").strip()
    url = normalize_deck_import_server_url(url)
    servers = get_deck_import_servers(username)

    if not original_url:
        return {"ok": False, "message": "Original server URL is required.", "servers": servers}
    if not label:
        return {"ok": False, "message": "Display name is required.", "servers": servers}
    if not url:
        return {
            "ok": False,
            "message": "Server URL must start with http:// or https://",
            "servers": servers,
        }

    default_url = "http://conquestdb.com/api/iridial/"
    if url == default_url:
        return {
            "ok": False,
            "message": "That server is already available as the default.",
            "servers": servers,
        }

    found = False
    updated = []
    for server in servers:
        if server["url"] == original_url:
            found = True
            continue
        if server["url"] == url:
            return {
                "ok": False,
                "message": "Another saved server already uses that URL.",
                "servers": servers,
            }
        updated.append(server)

    if not found:
        return {
            "ok": False,
            "message": "That server was not found on your account.",
            "servers": servers,
        }

    updated.append({"label": label, "url": url})
    _write_deck_import_servers(username, updated)
    return {
        "ok": True,
        "message": "Server updated on your account.",
        "servers": updated,
        "url": url,
    }


def delete_deck_import_server(username, url):
    """Remove a private deck-import server from one account."""
    if not username:
        return {"ok": False, "message": "You must be logged in to delete a server.", "servers": []}

    url = normalize_deck_import_server_url(url)
    servers = get_deck_import_servers(username)
    if not url:
        return {"ok": False, "message": "Server URL is required.", "servers": servers}

    updated = [server for server in servers if server["url"] != url]
    if len(updated) == len(servers):
        return {
            "ok": False,
            "message": "That server was not found on your account.",
            "servers": servers,
        }

    _write_deck_import_servers(username, updated)
    return {
        "ok": True,
        "message": "Server removed from your account.",
        "servers": updated,
        "url": "http://conquestdb.com/api/iridial/",
    }


def update_settings(username, zoom=None, volume=None, cardback=None, background=None,
                    choices_box_h=None, choices_box_v=None, info_box_h=None, info_box_v=None):
    if not os.path.exists(os.path.join(os.getcwd(), "user_preferences_storage/")):
        os.mkdir(os.path.join(os.getcwd(), "user_preferences_storage/"))
    cwd = os.getcwd()
    settings_file = os.path.join(cwd, "user_preferences_storage/" + username + ".json")
    if not os.path.exists(settings_file):
        create_default_settings_file(username)
    with open(settings_file) as json_file:
        data = json.load(json_file)
        if zoom is not None:
            data["zoom"] = str(zoom)
        if volume is not None:
            data["volume"] = str(volume)
        if cardback is not None:
            if cardback == "Default":
                cardback = "Cardback"
            else:
                cardback = cardback.replace(" ", "_") + "_Cardback"
            if cardback not in valid_cardbacks:
                cardback = "Cardback"
            else:
                cardback = cardback
            data["cardback"] = cardback
        if background is not None:
            if background not in valid_backgrounds:
                background = "Imperial Aquila"
            data["background"] = background
        if choices_box_h is not None:
            data["choices_box_h"] = choices_box_h
        if choices_box_v is not None:
            data["choices_box_v"] = choices_box_v
        if info_box_h is not None:
            data["info_box_h"] = info_box_h
        if info_box_v is not None:
            data["info_box_v"] = info_box_v
    with open(settings_file, "w") as json_file:
        json.dump(data, json_file)
