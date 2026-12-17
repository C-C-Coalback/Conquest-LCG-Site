async def tomb_blade_squadron(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction):
    if not reaction.chosen_first_card and not reaction.chosen_second_card:
        if game_update_string[1] == primary_player.get_number():
            if primary_player.headquarters[unit_pos].get_ability() == "Tomb Blade Squadron":
                if not primary_player.headquarters[unit_pos].misc_ability_used:
                    primary_player.headquarters[unit_pos].misc_ability_used = True
                    reaction.chosen_first_card = True
                    reaction.misc_target_unit = (-2, unit_pos)
                    primary_player.set_aiming_reticle_in_play(-2, unit_pos, "blue")
