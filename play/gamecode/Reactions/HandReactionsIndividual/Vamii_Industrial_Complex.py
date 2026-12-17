async def vamii_industrial_complex(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction):
    if not reaction.chosen_first_card:
        card = primary_player.get_card_in_hand(hand_pos)
        if card is None:
            return None
        if card.get_is_unit():
            self.card_to_deploy = card
            print("card name: ", self.card_to_deploy.get_name())
            self.card_type_of_selected_card_in_hand = card.get_card_type()
            primary_player.aiming_reticle_coords_hand = hand_pos
            primary_player.aiming_reticle_color = "blue"
            reaction.chosen_first_card = True
