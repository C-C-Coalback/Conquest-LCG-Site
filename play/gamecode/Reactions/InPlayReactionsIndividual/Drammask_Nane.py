async def drammask_nane(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if game_update_string[1] == primary_player.get_number():
            if planet_pos == reaction.misc_target_planet:
                if not reaction.chosen_first_card:
                    if primary_player.sacrifice_card_in_play(planet_pos, unit_pos):
                        reaction.chosen_first_card = True
                        reaction.misc_counter = 4
                        reaction.misc_misc = []
                else:
                    if reaction.misc_misc is None:
                        reaction.misc_misc = []
                    if (planet_pos, unit_pos) not in reaction.misc_misc:
                        reaction.misc_misc.append((planet_pos, unit_pos))
                        primary_player.increase_attack_of_unit_at_pos(planet_pos, unit_pos, 1, expiration="EOP")
                        reaction.misc_counter = reaction.misc_counter - 1
                        primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
                        if reaction.misc_counter < 1:
                            primary_player.reset_all_aiming_reticles_play_hq()
                            self.delete_reaction()
