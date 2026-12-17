async def veteran_brother_maxos(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    if card.get_is_unit() and card.get_faction() == "Space Marines":
        if primary_player.spend_resources(card.get_cost()):
            if primary_player.add_card_to_planet(card, self.action_object.position_of_actioned_card[0]) != -1:
                primary_player.remove_card_from_hand(int(game_update_string[2]))
                primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                            self.action_object.position_of_actioned_card[1])
                self.action_cleanup()
                self.action_object.position_of_actioned_card = (-1, -1)
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Insufficient Resources for that unit.")
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Card is not a Space Marines army unit.")
