async def klan_totem(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction):
    if not reaction.chosen_first_card:
        if chosen_discard == int(primary_player.number):
            card = primary_player.get_card_in_discard(pos_discard)
            if card.get_name() in primary_player.cards_recently_destroyed:
                if card.get_has_deepstrike():
                    primary_player.aiming_reticle_coords_discard = pos_discard
                    reaction.misc_player_storage = card.get_name()
                    reaction.chosen_first_card = True
