async def drudgery(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard):
    if not self.action_object.chosen_first_card:
        if chosen_discard == int(primary_player.number):
            card = self.preloaded_find_card(primary_player.discard[pos_discard])
            if card.get_cost() < 4:
                if card.get_faction() != "Necrons" and card.get_card_type() == "Army":
                    self.action_object.chosen_first_card = True
                    self.misc_target_choice = card.get_name()
                    primary_player.aiming_reticle_coords_discard = pos_discard
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Card is not a non-Necrons unit.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Cost of the card is too great.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Drudgery only targets our discard pile.")
