async def thunderwolf_cavalry(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if abs(og_pla - planet_pos) == 1:
            if game_update_string[1] == primary_player.get_number():
                if primary_player.get_ability_given_pos(planet_pos, unit_pos) == "Thunderwolf Cavalry":
                    if primary_player.check_if_units_present(planet_pos):
                        primary_player.switch_locations_of_units(planet_pos, unit_pos, og_pla, 0)
                        self.delete_reaction()
                    else:
                        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                          "No unit for Thunderwolf Cavalry to switch with.")
