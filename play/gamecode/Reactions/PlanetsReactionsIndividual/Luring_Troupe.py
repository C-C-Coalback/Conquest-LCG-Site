async def luring_troupe(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if reaction.chosen_first_card:
        planet_pos, unit_pos = reaction.misc_target_unit
        if abs(planet_pos - chosen_planet) == 1:
            target_player = self.p1
            if reaction.misc_target_player == self.name_2:
                target_player = self.p2
            target_player.reset_aiming_reticle_in_play(planet_pos, unit_pos)
            target_player.move_unit_to_planet(planet_pos, unit_pos, chosen_planet)
            self.delete_reaction()
