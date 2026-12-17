async def heretek_inventor(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    p_num, origin_planet, origin_pos = self.reactions_needing_resolving[0].get_position_unit_triggering()
    if origin_planet != chosen_planet:
        secondary_player.move_unit_to_planet(origin_planet, origin_pos, chosen_planet)
        self.delete_reaction()
