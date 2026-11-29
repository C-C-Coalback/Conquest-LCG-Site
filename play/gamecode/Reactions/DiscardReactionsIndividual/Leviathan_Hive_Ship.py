async def leviathan_hive_ship(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction):
    if chosen_discard == int(primary_player.number):
        card = primary_player.get_card_in_discard(pos_discard)
        if card.get_name() in primary_player.cards_recently_destroyed:
            if card.get_has_hive_mind() and card.get_card_type() == "Army" and card.get_cost() < 4:
                primary_player.aiming_reticle_coords_discard = pos_discard
                reaction.chosen_first_card = True
