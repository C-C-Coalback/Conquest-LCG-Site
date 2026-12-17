async def mordatyne(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    og_pla, og_pos = reaction.misc_target_unit
    if reaction.chosen_first_card:
        if abs(chosen_planet - og_pla) == 1:
            primary_player.reset_aiming_reticle_in_play(og_pla, og_pos)
            primary_player.move_unit_to_planet(og_pla, og_pos, chosen_planet)
            self.start_next_activity(primary_player.name_player, self.reactions_needing_resolving[0].get_planet_pos())
            self.delete_reaction()
