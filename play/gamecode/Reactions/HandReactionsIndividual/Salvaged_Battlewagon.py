async def salvaged_battlewagon(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction):
    if not reaction.chosen_first_card:
        card = primary_player.get_card_in_hand(int(game_update_string[2]))
        if card is None:
            return None
        if card.get_faction() == "Orks" and card.get_cost() < 4 and card.get_card_type() == "Army":
            primary_player.aiming_reticle_coords_hand = int(game_update_string[2])
            primary_player.aiming_reticle_color = "blue"
            reaction.chosen_first_card = True
