async def interceptor_squad(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if not reaction.chosen_first_card:
        p_num, origin_planet, origin_pos = self.reactions_needing_resolving[0].get_position_unit_triggering()
        if abs(origin_planet - chosen_planet) == 1:
            can_move = False
            for i in range(primary_player.count_units_at_planet(chosen_planet)):
                if primary_player.get_card_given_pos(chosen_planet, i).just_entered_play:
                    can_move = True
            if not can_move:
                for i in range(secondary_player.count_units_at_planet(chosen_planet)):
                    if secondary_player.get_card_given_pos(chosen_planet, i).just_entered_play:
                        can_move = True
            if can_move:
                primary_player.reset_aiming_reticle_in_play(origin_planet, origin_pos)
                primary_player.move_unit_to_planet(origin_planet, origin_pos, chosen_planet)
                reaction.chosen_first_card = True
                reaction.misc_target_planet = chosen_planet
