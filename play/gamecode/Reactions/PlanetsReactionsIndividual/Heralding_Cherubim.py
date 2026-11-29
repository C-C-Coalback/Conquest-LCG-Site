async def heralding_cherubim(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    p_num, origin_planet, origin_pos = self.reactions_needing_resolving[0].get_position_unit_triggering()
    warlord_pla, warlord_pos = primary_player.get_location_of_warlord()
    if warlord_pla != -2:
        if abs(warlord_pla - chosen_planet) == 1:
            primary_player.move_unit_to_planet(origin_planet, origin_pos, chosen_planet)
            self.delete_reaction()
