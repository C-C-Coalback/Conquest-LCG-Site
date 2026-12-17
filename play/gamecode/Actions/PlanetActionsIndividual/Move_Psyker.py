async def move_psyker(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if self.action_object.chosen_first_card:
        planet_pos, unit_pos = self.action_object.misc_target_unit
        if chosen_planet != planet_pos:
            primary_player.reset_aiming_reticle_in_play(planet_pos, unit_pos)
            primary_player.move_unit_to_planet(planet_pos, unit_pos, chosen_planet)
            primary_player.resolve_played_any_event()
            self.action_cleanup()
