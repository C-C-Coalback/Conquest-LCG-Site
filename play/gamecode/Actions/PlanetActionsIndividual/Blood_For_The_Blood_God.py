async def blood_for_the_blood_god(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    self.queue_special_damage_begins_sound()
    for i in range(primary_player.count_units_at_planet(chosen_planet)):
        if primary_player.get_damage_given_pos(chosen_planet, i) == 0:
            primary_player.assign_damage_to_pos(chosen_planet, i, 1, by_enemy_unit=False)
    for i in range(secondary_player.count_units_at_planet(chosen_planet)):
        if not secondary_player.get_immune_to_enemy_events(chosen_planet, i):
            if secondary_player.get_damage_given_pos(chosen_planet, i) == 0:
                secondary_player.assign_damage_to_pos(chosen_planet, i, 1, by_enemy_unit=False)
    self.action_cleanup()
