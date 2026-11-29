async def teleportarium(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if primary_player.get_number() == game_update_string[1]:
        if not self.action_object.chosen_first_card:
            if self.get_blue_icon(planet_pos):
                if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                    if primary_player.get_cost_given_pos(planet_pos, unit_pos) < 4:
                        if primary_player.get_faction_given_pos(planet_pos, unit_pos) == "Space Marines":
                            self.action_object.chosen_first_card = True
                            self.action_object.misc_target_unit = (planet_pos, unit_pos)
                            primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                              "Card is not a Space Marines unit.")
                    else:
                        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                          "Cost of the unit is too high.")
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Card is not an army unit.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not at a blue planet.")
