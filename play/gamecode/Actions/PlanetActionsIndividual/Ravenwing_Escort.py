async def ravenwing_escort(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if self.action_object.chosen_first_card:
        if self.action_object.misc_target_planet != chosen_planet:
            origin_planet, origin_pos = self.action_object.misc_target_unit
            primary_player.reset_aiming_reticle_in_play(origin_planet, origin_pos)
            primary_player.move_unit_to_planet(origin_planet, origin_pos, chosen_planet)
            self.action_object.misc_target_unit = (-1, -1)
            self.action_cleanup()
