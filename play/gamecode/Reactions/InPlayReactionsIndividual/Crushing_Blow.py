async def crushing_blow(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if game_update_string[1] == secondary_player.get_number():
            if not secondary_player.get_immune_to_enemy_events(planet_pos, unit_pos):
                if secondary_player.get_valid_crushing_blow_given_pos(planet_pos, unit_pos):
                    secondary_player.assign_damage_to_pos(planet_pos, unit_pos, 1, preventable=False,
                                                          by_enemy_unit=False)
                    if primary_player.search_hand_for_card("Crushing Blow"):
                        self.create_reaction("Crushing Blow", primary_player.name_player,
                                             (int(primary_player.number), -1, -1))
                    self.queue_special_damage_begins_sound()
                    self.delete_reaction()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      current_reaction + " cannot deal damage to that unit.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  current_reaction + " cannot deal damage to units that are immune to enemy events.")
