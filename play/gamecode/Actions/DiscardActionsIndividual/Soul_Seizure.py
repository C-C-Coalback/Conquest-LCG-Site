async def soul_seizure(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard):
    if not self.action_object.chosen_first_card:
        if chosen_discard == int(secondary_player.number):
            card = self.preloaded_find_card(secondary_player.discard[pos_discard])
            if card.get_card_type() == "Army":
                if card.get_cost(primary_player.urien_relevant) <= primary_player.soul_seizure_value:
                    self.action_object.chosen_first_card = True
                    secondary_player.aiming_reticle_coords_discard = pos_discard
                    self.anrakyr_unit_position = pos_discard
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Cost of the card is too great.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not a unit.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Soul Seizure targets the enemy discard.")
