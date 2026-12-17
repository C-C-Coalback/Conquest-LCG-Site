async def burna_boyz(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if primary_player.get_number() != game_update_string[1]:
            origin_planet = og_pla
            if int(game_update_string[2]) == origin_planet:
                _, prev_def_planet, prev_def_pos = self.last_defender_position
                target_unit_pos = int(game_update_string[3])
                if target_unit_pos == prev_def_pos:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target", "Can't select last defender")
                else:
                    self.queue_special_damage_begins_sound()
                    secondary_player.assign_damage_to_pos(origin_planet, target_unit_pos, 1,
                                                          rickety_warbuggy=True)
                    secondary_player.set_aiming_reticle_in_play(origin_planet, target_unit_pos,
                                                                "blue")
                    self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                    self.delete_reaction()
