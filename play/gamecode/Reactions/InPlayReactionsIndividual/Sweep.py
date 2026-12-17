async def sweep(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if game_update_string[1] == secondary_player.number:
            if planet_pos == og_pla:
                if secondary_player.get_card_given_pos(planet_pos, unit_pos).valid_sweep_target:
                    shadow = True
                    if primary_player.get_card_type_given_pos(og_pla, og_pos) != "Army":
                        shadow = False
                    elif primary_player.get_cost_given_pos(og_pla, og_pos) > 2:
                        shadow = False
                    can_shield = True
                    if primary_player.get_armorbane_given_pos(og_pla, og_pos):
                        can_shield = False
                    secondary_player.assign_damage_to_pos(planet_pos, unit_pos,
                                                          self.sweep_value, can_shield=can_shield,
                                                          rickety_warbuggy=True, shadow_field_possible=shadow)
                    self.delete_reaction()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "That unit is not a valid Sweep target.")
