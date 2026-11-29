async def tomb_blade_squadron(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if reaction.chosen_first_card and not reaction.chosen_second_card:
        current_planet, current_position = reaction.misc_target_unit
        if current_planet != chosen_planet:
            primary_player.move_unit_to_planet(current_planet, current_position, chosen_planet, card_effect=True)
            reaction.chosen_second_card = True
            new_pos = primary_player.count_units_at_planet(chosen_planet) - 1
            reaction.misc_target_unit = (chosen_planet, new_pos)
            self.reactions_needing_resolving[0].set_position_unit_triggering((int(primary_player.number), chosen_planet, new_pos))
