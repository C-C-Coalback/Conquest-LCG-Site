async def aunlen(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if primary_player.valid_aunlen_planets[chosen_planet]:
        if primary_player.check_if_units_present(chosen_planet):
            if self.planet_array[chosen_planet] != "Jaricho" and \
                    (self.planet_array[chosen_planet] != "Nectavus XI" or
                     self.resolve_remaining_cs_after_reactions):
                self.delete_reaction()
                primary_player.valid_aunlen_planets[chosen_planet] = False
                self.need_to_resolve_battle_ability = True
                self.resolving_search_box = True
                self.battle_ability_to_resolve = self.get_planet_ability_given_pos(chosen_planet)
                self.player_resolving_battle_ability = primary_player.name_player
                self.number_resolving_battle_ability = primary_player.number
                self.choices_available = ["Yes", "No"]
                self.choice_context = "Resolve Battle Ability?"
                self.name_player_making_choices = primary_player.name_player
                self.tense_negotiations_active = True
            else:
                self.delete_reaction()
