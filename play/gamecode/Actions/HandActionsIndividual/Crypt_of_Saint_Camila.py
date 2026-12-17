async def crypt_of_saint_camila(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    if not self.action_object.chosen_first_card:
        card = primary_player.get_card_in_hand(hand_pos)
        if card is None:
            return None
        if not card.check_for_a_trait("Elite"):
            if card.get_faction() == "Space Marines":
                if card.get_card_type() == "Army":
                    self.action_object.chosen_first_card = True
                    primary_player.aiming_reticle_coords_hand = int(game_update_string[2])
                    primary_player.aiming_reticle_color = "blue"
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Card is not an army unit.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not a Space Marines unit.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Crypt of Saint Camila cannot put Elite units into play.")
