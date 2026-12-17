async def torturer_of_worlds(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.get_number():
        if self.replaced_planets[planet_pos]:
            if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                if self.action_object.misc_target_unit[0] != planet_pos:
                    if not self.action_object.chosen_first_card:
                        self.action_object.misc_target_unit = (planet_pos, unit_pos)
                        self.action_object.chosen_first_card = True
                        primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
                    else:
                        og_pla, og_pos = self.action_object.misc_target_unit
                        primary_player.reset_aiming_reticle_in_play(og_pla, og_pos)
                        primary_player.switch_locations_of_units(og_pla, og_pos, planet_pos, unit_pos)
                        primary_player.resolve_played_any_event()
                        self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not an army unit.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Planet has not been replaced.")
