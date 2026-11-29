async def archons_palace(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    self.action_object.misc_target_planet = chosen_planet
    self.choices_available = ["Cards", "Resources"]
    self.choice_context = "Archon's Palace"
    self.name_player_making_choices = primary_player.name_player
