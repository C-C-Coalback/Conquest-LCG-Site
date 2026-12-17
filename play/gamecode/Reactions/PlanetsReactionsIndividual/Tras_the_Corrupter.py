async def tras_the_corrupter(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    reaction.misc_target_planet = chosen_planet
    await self.send_update_message("Replacing " + self.planet_array[chosen_planet] + ". Choose new planet.")
    self.choices_available = self.available_breach_planets
    if not self.choices_available:
        await self.send_update_message("No planets left to replace with!")
        self.delete_reaction()
    else:
        self.create_choices(
            self.choices_available,
            general_imaging_format="All Planets"
        )
        self.choice_context = "Tras Replacement"
        self.name_player_making_choices = primary_player.name_player
        self.resolving_search_box = True
