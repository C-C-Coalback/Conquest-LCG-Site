async def spore_chimney(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    self.infest_planet(chosen_planet, primary_player)
    self.delete_reaction()

