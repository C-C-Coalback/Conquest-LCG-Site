async def howling_exarch(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if planet_pos == og_pla:
            if (int(game_update_string[1]), planet_pos, unit_pos) not in reaction.misc_misc:
                reaction.misc_misc.append((int(game_update_string[1]), planet_pos, unit_pos))
                player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos)
                if len(reaction.misc_misc) > 1:
                    primary_player.reset_all_aiming_reticles_play_hq()
                    for i in range(len(reaction.misc_misc)):
                        num, planet_pos, unit_pos = reaction.misc_misc[i]
                        if num == 1:
                            self.p1.reset_aiming_reticle_in_play(planet_pos, unit_pos)
                            self.p1.assign_damage_to_pos(planet_pos, unit_pos, 1)
                        else:
                            self.p2.reset_aiming_reticle_in_play(planet_pos, unit_pos)
                            self.p2.assign_damage_to_pos(planet_pos, unit_pos, 1)
                    self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                    self.delete_reaction()
                    reaction.misc_misc = None
