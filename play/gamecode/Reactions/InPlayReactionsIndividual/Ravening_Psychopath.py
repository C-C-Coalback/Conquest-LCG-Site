async def ravening_psychopath(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if game_update_string[1] == secondary_player.number:
            if planet_pos == og_pla:
                if secondary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                    secondary_player.assign_damage_to_pos(planet_pos, unit_pos, 1, shadow_field_possible=True,
                                                          rickety_warbuggy=True)
                    self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                    self.delete_reaction()
                    self.queue_special_damage_begins_sound()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      current_reaction + " can only target army units.")
