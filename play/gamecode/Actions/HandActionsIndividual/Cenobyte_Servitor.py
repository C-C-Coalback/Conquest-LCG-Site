async def cenobyte_servitor(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    if not self.action_object.chosen_first_card:
        card = primary_player.get_card_in_hand(int(game_update_string[2]))
        if card is None:
            return None
        if card.get_card_type() == "Attachment":
            if card.check_for_a_trait("Relic"):
                self.action_object.chosen_first_card = True
                primary_player.aiming_reticle_coords_hand = int(game_update_string[2])
                primary_player.aiming_reticle_color = "blue"
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Attachment is not a Relic.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not an attachment.")
