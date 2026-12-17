async def deathstorm_drop_pod(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if game_update_string[1] == secondary_player.number:
            att_num, att_pla, att_pos = self.reactions_needing_resolving[0].get_position_unit_triggering()
            if att_pla == planet_pos:
                if secondary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                    secondary_player.assign_damage_to_pos(planet_pos, unit_pos, 1, by_enemy_unit=False)
                    self.delete_reaction()
                    self.queue_special_damage_begins_sound()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      current_reaction + " can only target army units.")
