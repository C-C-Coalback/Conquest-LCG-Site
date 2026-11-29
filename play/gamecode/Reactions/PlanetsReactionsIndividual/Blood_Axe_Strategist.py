async def blood_axe_strategist(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if abs(planet_pos - chosen_planet) == 1:
        primary_player.move_unit_to_planet(planet_pos, unit_pos, chosen_planet)
        self.delete_reaction()
