async def the_emperors_retribution(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if reaction.chosen_first_card:
        og_pla, og_pos = reaction.misc_target_unit
        if chosen_planet != self.round_number:
            primary_player.reset_aiming_reticle_in_play(og_pla, og_pos)
            primary_player.move_unit_to_planet(og_pla, og_pos, chosen_planet)
            last_el_index = primary_player.count_units_at_planet(chosen_planet) - 1
            primary_player.get_card_given_pos(chosen_planet, last_el_index).command_until_combat += 1
            self.delete_reaction()
