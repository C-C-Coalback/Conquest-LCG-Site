from ...Phases import CommandPhase

async def sautekh_royal_crypt(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    secondary_player.sautekh_royal_crypt = chosen_planet
    await self.send_update_message(self.planet_array[chosen_planet] +
                                   " was predicted as the warlord commit location.")
    self.delete_reaction()
    await CommandPhase.update_game_event_command_section(self, secondary_player.name_player, game_update_string)
