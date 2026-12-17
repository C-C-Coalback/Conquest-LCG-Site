async def squadron_redeployment(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if self.action_object.chosen_first_card:
        self.action_object.position_of_actioned_card = (-1, -1)
        origin_planet, origin_pos = self.action_object.misc_target_unit
        dest_planet = chosen_planet
        primary_player.reset_aiming_reticle_in_play(origin_planet, origin_pos)
        primary_player.move_unit_to_planet(origin_planet, origin_pos, dest_planet)
        primary_player.resolve_played_any_event()
        self.action_cleanup()
