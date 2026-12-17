async def death_guard_preachers(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if planet_pos == og_pla:
            if not reaction.chosen_first_card:
                if player_owning_card.get_damage_given_pos(planet_pos, unit_pos) > 0:
                    if player_owning_card.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                        reaction.misc_target_unit = (planet_pos, unit_pos)
                        reaction.misc_target_player = player_owning_card.name_player
                        reaction.chosen_first_card = True
                        player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos)
                    else:
                        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                          current_reaction + " can only target army units.")
            else:
                if player_owning_card.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                    if reaction.misc_target_player != player_owning_card.name_player or \
                            reaction.misc_target_unit != (planet_pos, unit_pos):
                        og_player = self.p1
                        if reaction.misc_target_player == self.name_2:
                            og_player = self.p2
                        og_pla, og_pos = reaction.misc_target_unit
                        og_player.remove_damage_from_pos(og_pla, og_pos, 1)
                        og_player.reset_aiming_reticle_in_play(og_pla, og_pos)
                        player_owning_card.resolve_moved_damage_to_pos(planet_pos, unit_pos, 1)
                        self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                        self.delete_reaction()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      current_reaction + " can only target army units.")
