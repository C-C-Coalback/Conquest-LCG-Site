async def crushing_blow(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction):
    if game_update_string[1] == secondary_player.get_number():
        if not secondary_player.get_immune_to_enemy_events(planet_pos, unit_pos):
            secondary_player.assign_damage_to_pos(planet_pos, unit_pos, 1, preventable=False,
                                                  by_enemy_unit=False)
            self.delete_reaction()
            self.queue_special_damage_begins_sound()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target", " Unit is immune to enemy events.")
