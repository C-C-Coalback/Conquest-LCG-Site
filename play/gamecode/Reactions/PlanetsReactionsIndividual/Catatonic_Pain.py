async def catatonic_pain(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if abs(planet_pos - chosen_planet) == 1:
        secondary_player.move_unit_to_planet(planet_pos, unit_pos, chosen_planet)
        await primary_player.dark_eldar_event_played()
        primary_player.torture_event_played("Catatonic Pain")
        self.delete_reaction()
