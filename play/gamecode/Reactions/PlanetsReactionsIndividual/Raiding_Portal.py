async def raiding_portal(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if reaction.chosen_first_card:
        if chosen_planet != reaction.misc_target_planet:
            if self.get_red_icon(chosen_planet):
                og_pla, og_pos = reaction.misc_target_unit
                primary_player.get_card_given_pos(og_pla, og_pos).increase_extra_command_until_end_of_phase(1)
                primary_player.reset_aiming_reticle_in_play(og_pla, og_pos)
                primary_player.move_unit_to_planet(og_pla, og_pos, chosen_planet)
                if primary_player.search_card_in_hq("Raiding Portal", ready_relevant=True):
                    self.create_reaction("Raiding Portal", primary_player.name_player,
                                         (int(primary_player.get_number()), og_pla, -1))
                self.delete_reaction()
