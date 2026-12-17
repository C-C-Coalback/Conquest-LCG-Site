async def hive_ship_tendrils(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction):
    if not reaction.chosen_first_card:
        if chosen_discard == int(primary_player.number):
            card = primary_player.get_card_in_discard(pos_discard)
            if card.get_card_type() == "Army" and card.get_has_hive_mind():
                primary_player.aiming_reticle_coords_discard = pos_discard
                reaction.chosen_first_card = True
