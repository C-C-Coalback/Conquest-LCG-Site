async def infernal_gateway(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    if not self.action_object.chosen_first_card:
        card = self.preloaded_find_card(primary_player.cards[hand_pos])
        if card.get_is_unit():
            if card.get_faction() == "Chaos":
                if card.get_cost() <= 3:
                    primary_player.aiming_reticle_coords_hand_2 = int(game_update_string[2])
                    primary_player.aiming_reticle_color = "blue"
                    self.action_object.chosen_first_card = True
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Cost of card is too great.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not a Chaos unit.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not an army unit.")
    else:
        await self.send_update_message("already chosen a valid unit for infernal gateway")

