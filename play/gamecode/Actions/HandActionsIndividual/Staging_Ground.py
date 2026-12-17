async def staging_ground(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    card = primary_player.get_card_in_hand(int(game_update_string[2]))
    if card is None:
        return None
    if card.get_is_unit():
        if card.get_cost() < 3:
            self.action_object.chosen_first_card = True
            self.card_to_deploy = card
            primary_player.aiming_reticle_color = "blue"
            primary_player.aiming_reticle_coords_hand = hand_pos
            self.card_type_of_selected_card_in_hand = "Army"
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Unit cost is too great.")
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Card is not an army unit.")
