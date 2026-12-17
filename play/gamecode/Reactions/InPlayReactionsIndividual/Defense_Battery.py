async def defense_battery(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if reaction.chosen_first_card:
            if game_update_string[1] == secondary_player.get_number():
                if secondary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                    if secondary_player.get_card_given_pos(planet_pos, unit_pos).valid_defense_battery_target:
                        self.queue_special_damage_begins_sound()
                        secondary_player.assign_damage_to_pos(planet_pos, unit_pos, 2, by_enemy_unit=False)
                        self.delete_reaction()
                    else:
                        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                          current_reaction + " cannot target that unit.")
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      current_reaction + " can only target army units.")
