async def the_broken_sigil(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if chosen_planet != 0:
        await self.send_update_message("Chosen " + self.planet_array[chosen_planet] +
                                       " for Broken Sigil. Please choose the effect.")
        primary_player.broken_sigil_planet = chosen_planet
        self.choice_context = "The Broken Sigil Effect"
        self.choices_available = ["Sacrifice Unit", "Draw Three Cards"]
        self.name_player_making_choices = primary_player.name_player
        self.resolving_search_box = True
