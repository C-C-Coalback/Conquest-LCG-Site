async def awake_the_sleepers(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard):
    if chosen_discard == int(primary_player.number):
        card = primary_player.get_card_in_discard(pos_discard)
        if card.get_faction() == "Necrons":
            primary_player.shuffle_card_in_discard_into_deck(pos_discard)
