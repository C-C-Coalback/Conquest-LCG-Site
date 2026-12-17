async def launch_pads(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    card = primary_player.get_card_in_hand(int(game_update_string[2]))
    if card is None:
        return None
    if card.get_is_unit():
        if card.get_cost() == 3 and card.get_faction() == "Space Marines":
            self.action_object.chosen_first_card = True
            self.card_to_deploy = card
            primary_player.aiming_reticle_color = "blue"
            primary_player.aiming_reticle_coords_hand = hand_pos
            self.card_type_of_selected_card_in_hand = "Army"
