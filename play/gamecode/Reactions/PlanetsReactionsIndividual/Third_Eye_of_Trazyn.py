async def third_eye_of_trazyn(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if reaction.chosen_first_card:
        if abs(reaction.misc_target_planet - chosen_planet) == 1:
            og_pla, og_pos = reaction.misc_target_unit
            primary_player.reset_aiming_reticle_in_play(og_pla, og_pos)
            primary_player.move_unit_to_planet(og_pla, og_pos, chosen_planet)
            self.delete_reaction()
