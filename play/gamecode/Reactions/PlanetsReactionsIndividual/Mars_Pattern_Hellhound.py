async def mars_pattern_hellhound(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if abs(chosen_planet - planet_pos) == 1:
        unit_moved_there = False
        for i in range(secondary_player.count_units_at_planet(chosen_planet)):
            if secondary_player.get_card_given_pos(chosen_planet, i).card_moved_recently:
                unit_moved_there = True
        if unit_moved_there:
            _, og_pla, og_pos = self.reactions_needing_resolving[0].get_position_unit_triggering()
            primary_player.reset_aiming_reticle_in_play(og_pla, og_pos)
            primary_player.move_unit_to_planet(og_pla, og_pos, chosen_planet)
            self.delete_reaction()
