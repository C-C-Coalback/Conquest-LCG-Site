async def drifting_spore_mines(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if not reaction.chosen_first_card:
        if abs(chosen_planet - planet_pos) == 1:
            secondary_player.move_unit_to_planet(planet_pos, unit_pos, chosen_planet)
            last_element_index = secondary_player.count_units_at_planet(chosen_planet) - 1
            reaction.misc_target_unit = (chosen_planet, last_element_index)
            self.reactions_needing_resolving[0].set_player_resolving_reaction(secondary_player.name_player)
            self.choices_available = ["Yes", "No"]
            self.choice_context = "Damage Drifting Spore Mines?"
            self.resolving_search_box = True
            self.name_player_making_choices = secondary_player.name_player
