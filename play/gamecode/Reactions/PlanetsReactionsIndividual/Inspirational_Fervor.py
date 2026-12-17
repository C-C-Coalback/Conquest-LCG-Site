async def inspirational_fervor(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if reaction.chosen_first_card:
        if chosen_planet != reaction.misc_target_planet:
            i = 0
            og_planet = reaction.misc_target_planet
            while i < primary_player.count_units_at_planet(og_planet):
                if primary_player.get_card_given_pos(og_planet, i).aiming_reticle_color == "blue":
                    primary_player.reset_aiming_reticle_in_play(og_planet, i)
                    primary_player.move_unit_to_planet(og_planet, i, chosen_planet)
                    i = i - 1
                i = i + 1
            self.delete_reaction()
