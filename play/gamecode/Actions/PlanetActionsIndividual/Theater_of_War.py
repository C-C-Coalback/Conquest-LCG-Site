async def theater_of_war(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    primary_player.resolve_played_any_event()
    self.action_cleanup()
    self.need_to_resolve_battle_ability = True
    self.battle_ability_to_resolve = self.get_planet_ability_given_pos(chosen_planet)
    self.player_resolving_battle_ability = primary_player.name_player
    self.number_resolving_battle_ability = str(primary_player.number)
    self.choices_available = ["Yes", "No"]
    self.choice_context = "Resolve Battle Ability?"
    self.name_player_making_choices = primary_player.name_player
    self.tense_negotiations_active = True
    self.theater_of_war_active = True
