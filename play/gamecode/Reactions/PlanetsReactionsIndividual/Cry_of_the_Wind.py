async def cry_of_the_wind(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if reaction.chosen_first_card:
        origin_planet, origin_pos = reaction.misc_target_unit
        target_player = primary_player
        if reaction.misc_target_player != target_player.name_player:
            target_player = secondary_player
        if abs(origin_planet - chosen_planet) == 1:
            target_player.reset_aiming_reticle_in_play(origin_planet, origin_pos)
            target_player.move_unit_to_planet(origin_planet, origin_pos, chosen_planet)
            primary_player.resolve_played_any_event()
            self.delete_reaction()
