async def burgeoning_incubation(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    primary_player.burgeoning_incubation_target = chosen_planet
    self.delete_reaction()
