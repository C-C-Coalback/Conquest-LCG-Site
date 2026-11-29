async def heavy_flamer_retributor(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if secondary_player.get_number() == game_update_string[1]:
            if planet_pos == og_pla:
                if reaction.misc_misc is None:
                    reaction.misc_misc = []
                if (planet_pos, unit_pos) not in reaction.misc_misc:
                    reaction.misc_misc.append((planet_pos, unit_pos))
                    secondary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
                    if len(reaction.misc_misc) >= reaction.misc_counter:
                        for i in range(len(reaction.misc_misc)):
                            self.queue_special_damage_begins_sound()
                            current_pla, current_pos = reaction.misc_misc[i]
                            secondary_player.assign_damage_to_pos(current_pla, current_pos, 1,
                                                                  rickety_warbuggy=True)
                        reaction.misc_misc = None
                        self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                        self.delete_reaction()
