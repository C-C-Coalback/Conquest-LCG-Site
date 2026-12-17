async def declare_the_crusade(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    planet_to_add = self.misc_target_choice
    planet_to_remove = self.planet_array[chosen_planet]
    self.planets_removed_from_game.remove(planet_to_add)
    self.planets_removed_from_game.append(planet_to_remove)
    self.planet_array[chosen_planet] = planet_to_add
    self.delete_reaction()
