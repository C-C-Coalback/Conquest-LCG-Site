async def smash_n_bash(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if not self.action_object.chosen_first_card:
        if not secondary_player.check_for_warlord(chosen_planet):
            for i in range(primary_player.count_units_at_planet(chosen_planet)):
                primary_player.assign_damage_to_pos(chosen_planet, i, 1, by_enemy_unit=False)
            self.action_object.misc_counter = 3
            self.action_object.misc_target_planet = chosen_planet
            self.action_object.chosen_first_card = True
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Enemy warlord is present.")
