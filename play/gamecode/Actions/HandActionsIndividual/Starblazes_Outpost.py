async def starblazes_outpost(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    if self.action_object.chosen_first_card:
        card = primary_player.get_card_in_hand(int(game_update_string[2]))
        if card is None:
            return None
        if card.get_card_type() == "Army":
            if card.get_faction() == "Tau":
                if card.get_cost() <= self.action_object.misc_counter:
                    primary_player.add_card_to_planet(card, self.action_object.misc_target_planet)
                    primary_player.remove_card_from_hand(int(game_update_string[2]))
                    primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                                self.action_object.position_of_actioned_card[1])
                    self.action_cleanup()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Cost of the unit is higher than the cost of the returned unit.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not a Tau unit.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not an army unit.")
