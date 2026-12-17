async def obedience(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if reaction.chosen_first_card:
        origin_planet, origin_pos = reaction.misc_target_unit
        new_planet = int(game_update_string[1])
        primary_player.reset_aiming_reticle_in_play(origin_planet, origin_pos)
        primary_player.move_unit_to_planet(origin_planet, origin_pos, new_planet)
        self.delete_reaction()
