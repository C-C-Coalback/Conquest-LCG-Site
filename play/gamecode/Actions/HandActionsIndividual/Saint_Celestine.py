async def saint_celestine(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    if not self.action_object.chosen_first_card:
        if card.get_is_unit():
            if not card.check_for_a_trait("Elite"):
                primary_player.aiming_reticle_coords_hand = hand_pos
                primary_player.aiming_reticle_color = "blue"
                self.action_object.chosen_first_card = True
                self.action_object.misc_counter = card.get_cost()
                if self.action_object.misc_counter < 1:
                    target_planet = self.action_object.position_of_actioned_card[0]
                    del primary_player.cards[hand_pos]
                    primary_player.add_card_to_planet(card, target_planet)
                    primary_player.aiming_reticle_coords_hand = None
                    primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0], self.action_object.position_of_actioned_card[1])
                    self.action_cleanup()
                else:
                    await self.send_update_message("Please pay " + str(self.action_object.misc_counter) + " faith.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Saint Celestine cannot put Elite units into play.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not an army unit.")
