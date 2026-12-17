async def kugath_plaguefather(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if planet_pos == og_pla:
            if primary_player.number == game_update_string[1]:
                if unit_pos != og_pos:
                    primary_player.remove_damage_from_pos(self.reactions_needing_resolving[0].get_planet_pos(),
                                                          self.reactions_needing_resolving[0].get_unit_pos(), 1)
                    primary_player.assign_damage_to_pos(planet_pos, unit_pos, 1, can_shield=False, is_reassign=True,
                                                        rickety_warbuggy=True)
                    self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                    self.delete_reaction()
            else:
                primary_player.remove_damage_from_pos(og_pla, og_pos, 1)
                secondary_player.resolve_moved_damage_to_pos(planet_pos, unit_pos, 1)
                self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                self.delete_reaction()
