async def ksimyen_orbital_city(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if self.action_object.chosen_first_card:
        origin_planet, origin_pos = self.action_object.misc_target_unit
        primary_player.reset_aiming_reticle_in_play(origin_planet, origin_pos)
        primary_player.move_unit_to_planet(origin_planet, origin_pos, chosen_planet)
        new_pos = primary_player.count_units_at_planet(chosen_planet) - 1
        primary_player.ready_given_pos(chosen_planet, new_pos)
        self.action_cleanup()
