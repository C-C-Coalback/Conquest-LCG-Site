async def iridescent_wand(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if planet_pos == self.action_object.misc_target_planet:
        if player_owning_card.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
            if self.action_object.misc_target_unit != (planet_pos, unit_pos):
                self.action_object.misc_target_unit = (planet_pos, unit_pos)
                player_owning_card.get_card_given_pos(planet_pos, unit_pos).increase_sweep_eop(1)
                self.action_object.misc_counter = self.action_object.misc_counter - 1
                if self.action_object.misc_counter < 1:
                    self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Must target two different units.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not an army unit.")
