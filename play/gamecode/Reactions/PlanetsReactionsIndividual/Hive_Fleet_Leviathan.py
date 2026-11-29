async def hive_fleet_leviathan(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if not self.infested_planets[chosen_planet]:
        self.infest_planet(chosen_planet, primary_player)
        self.delete_reaction()
