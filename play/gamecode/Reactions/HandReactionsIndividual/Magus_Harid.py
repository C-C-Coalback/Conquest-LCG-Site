async def magus_harid(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction):
    if not reaction.chosen_first_card:
        reaction.misc_player_storage = hand_pos
        reaction.chosen_first_card = True
        primary_player.aiming_reticle_coords_hand = hand_pos
        primary_player.aiming_reticle_color = "blue"
