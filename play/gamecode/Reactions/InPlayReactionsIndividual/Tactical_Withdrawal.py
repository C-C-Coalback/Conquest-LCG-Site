async def tactical_withdrawal(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if reaction.chosen_first_card:
            if game_update_string[1] == primary_player.get_number():
                dest = reaction.misc_target_planet
                if planet_pos == og_pla:
                    primary_player.move_unit_to_planet(planet_pos, unit_pos, dest)
