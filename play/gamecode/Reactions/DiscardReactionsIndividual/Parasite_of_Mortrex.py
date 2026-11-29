async def parasite_of_mortrex(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction):
    if not reaction.chosen_first_card:
        if chosen_discard == int(primary_player.number):
            card = primary_player.get_card_in_discard(pos_discard)
            if card.check_for_a_trait("Condition") and card.get_card_type() == "Attachment":
                primary_player.aiming_reticle_coords_discard = pos_discard
                reaction.misc_player_storage = card.get_name()
                reaction.chosen_first_card = True
                reaction.misc_counter = 1
