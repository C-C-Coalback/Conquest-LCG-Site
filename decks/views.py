from django.shortcuts import render
from django.template import loader
from django.http import HttpResponse, JsonResponse
from .consumers import get_card_names, deck_check_and_save
import requests
from django.views.decorators.csrf import csrf_exempt
import update_settings

DEFAULT_DECK_IMPORT_SERVER = "http://conquestdb.com/api/iridial/"


def decks(request):
    card_names = get_card_names(request.user.username)
    return render(request, "decks.html", {"auto_complete": card_names, "load_latest": False})


def decks_latest(request):
    card_names = get_card_names(request.user.username)
    return render(request, "decks.html", {"auto_complete": card_names, "load_latest": True})


def decks_import(request):
    custom_servers = []
    if request.user.is_authenticated:
        custom_servers = update_settings.get_deck_import_servers(request.user.username)
    return render(
        request,
        "decks_import.html",
        {
            "custom_servers": custom_servers,
            "default_server_url": DEFAULT_DECK_IMPORT_SERVER,
        },
    )


def _normalize_server_base(server_base):
    server_base = (server_base or "").strip()
    if not (server_base.startswith("http://") or server_base.startswith("https://")):
        return None
    if not server_base.endswith("/"):
        server_base = server_base + "/"
    return server_base


def _allowed_server_bases_for_user(user):
    allowed = {DEFAULT_DECK_IMPORT_SERVER}
    if user.is_authenticated:
        for server in update_settings.get_deck_import_servers(user.username):
            allowed.add(server["url"])
    return allowed


@csrf_exempt
def ajax_add_import_server(request):
    if request.method != "POST":
        return JsonResponse({"ok": False, "message": "Only POST requests allowed.", "servers": []})
    if not request.user.is_authenticated:
        return JsonResponse(
            {"ok": False, "message": "You must be logged in to add a private server.", "servers": []}
        )

    label = request.POST.get("label", "")
    url = request.POST.get("url", "")
    result = update_settings.add_deck_import_server(request.user.username, label, url)
    return JsonResponse(result)


@csrf_exempt
def ajax_edit_import_server(request):
    if request.method != "POST":
        return JsonResponse({"ok": False, "message": "Only POST requests allowed.", "servers": []})
    if not request.user.is_authenticated:
        return JsonResponse(
            {"ok": False, "message": "You must be logged in to edit a private server.", "servers": []}
        )

    result = update_settings.update_deck_import_server(
        request.user.username,
        request.POST.get("original_url", ""),
        request.POST.get("label", ""),
        request.POST.get("url", ""),
    )
    return JsonResponse(result)


@csrf_exempt
def ajax_delete_import_server(request):
    if request.method != "POST":
        return JsonResponse({"ok": False, "message": "Only POST requests allowed.", "servers": []})
    if not request.user.is_authenticated:
        return JsonResponse(
            {"ok": False, "message": "You must be logged in to delete a private server.", "servers": []}
        )

    result = update_settings.delete_deck_import_server(
        request.user.username,
        request.POST.get("url", ""),
    )
    return JsonResponse(result)


@csrf_exempt
def ajax_import(request):
    default_server_base = DEFAULT_DECK_IMPORT_SERVER
    server_base = _normalize_server_base(request.POST.get("server_base") or default_server_base)
    deck_key = request.POST.get("deck_key")

    if not deck_key:
        return JsonResponse({"message": "You have not entered anything into the key area."})

    if not server_base:
        server_base = default_server_base

    # Custom servers are private to the account that added them.
    allowed_bases = _allowed_server_bases_for_user(request.user)
    if server_base not in allowed_bases:
        return JsonResponse(
            {
                "message": "That server is not available on your account. "
                "Add it while logged in, or choose conquestdb.com."
            }
        )

    conquestdb_url = server_base + deck_key + "/"
    try:
        response = requests.get(conquestdb_url, timeout=15)
        response = response.json()
        flag = response["message"]
        if flag == "DECK FOUND":
            deck_content = response["deck_content"]
            data_from_check = deck_check_and_save(request.user.username, deck_content)
            if data_from_check["will_send"] or data_from_check["deck_exists"]:
                return JsonResponse({"message": "Found and saved deck"})
            return JsonResponse(
                {
                    "message": "Found deck, but invalid - "
                    + data_from_check["message"].replace("Feedback/", "")
                }
            )
        else:
            return JsonResponse({"message": "Failed to find a deck of the given key"})
    except Exception as e:
        print(e)
        return JsonResponse({"message": "could not reach ConquestDB"})
