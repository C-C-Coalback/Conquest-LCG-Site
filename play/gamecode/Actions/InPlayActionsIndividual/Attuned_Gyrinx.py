async def attuned_gyrinx(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if abs(self.action_object.position_of_actioned_card[0] - planet_pos) == 1:
        if self.action_object.misc_target_unit[0] != planet_pos:
            if game_update_string[1] == primary_player.number:
                if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                    self.action_object.misc_target_unit = (planet_pos, unit_pos)
                    self.action_object.misc_counter += 1
                    primary_player.increase_attack_of_unit_at_pos(planet_pos, unit_pos, 1, expiration="EOP")
                    primary_player.increase_health_of_unit_at_pos(planet_pos, unit_pos, 1, expiration="EOP")
                    await self.send_update_message(primary_player.get_name_given_pos(planet_pos, unit_pos) +
                                                   " gained +1 ATK and +1 HP!")
                    if self.action_object.misc_counter > 1:
                        self.action_cleanup()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Card is not an army unit.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Each unit must be at a different planet.")
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Must target units at adjacent planets.")
