async def theater_of_war_response(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    planet_name = self.planet_array[chosen_planet]
    if planet_name != self.forbidden_theater_of_war:
        warlord_pla, warlord_pos = primary_player.get_location_of_warlord()
        primary_player.exhaust_given_pos(warlord_pla, warlord_pos)
        self.delete_reaction()
        self.need_to_resolve_battle_ability = True
        self.battle_ability_to_resolve = self.get_planet_ability_given_pos(chosen_planet)
        self.player_resolving_battle_ability = primary_player.name_player
        self.number_resolving_battle_ability = str(primary_player.number)
        self.choices_available = ["Yes", "No"]
        self.choice_context = "Resolve Battle Ability?"
        self.name_player_making_choices = primary_player.name_player
        self.tense_negotiations_active = True
