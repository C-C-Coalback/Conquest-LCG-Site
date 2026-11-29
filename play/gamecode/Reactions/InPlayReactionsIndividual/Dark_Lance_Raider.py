async def dark_lance_raider(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if secondary_player.number == game_update_string[1]:
            if planet_pos == og_pla:
                if self.misc_target_choice == "1 dmg to 2":
                    if (planet_pos, unit_pos) not in reaction.misc_misc:
                        reaction.misc_misc.append((planet_pos, unit_pos))
                        secondary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
                        if len(reaction.misc_misc) > 1:
                            for i in range(len(reaction.misc_misc)):
                                og_pla, og_pos = reaction.misc_misc[i]
                                secondary_player.assign_damage_to_pos(og_pla, og_pos, 1, rickety_warbuggy=True)
                            self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                            self.delete_reaction()
                else:
                    secondary_player.assign_damage_to_pos(planet_pos, unit_pos, 3, rickety_warbuggy=True)
                    self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                    self.delete_reaction()
