async def myriad_excesses(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if not reaction.chosen_first_card:
        self.reactions_needing_resolving[0].set_player_resolving_reaction(secondary_player.name_player)
        reaction.misc_counter = chosen_planet
        reaction.chosen_first_card = True
        await self.send_update_message("Planet confirmed. Opponent choose planet.")
    else:
        secondary_player.summon_token_at_planet("Cultist", reaction.misc_counter)
        secondary_player.summon_token_at_planet("Cultist", reaction.misc_counter)
        if reaction.misc_counter == chosen_planet:
            last_el = secondary_player.count_units_at_planet(chosen_planet) - 1
            reaction.misc_target_unit = (chosen_planet, last_el)
            self.choices_available = ["Take Control", "Destroy", "Do Nothing"]
            self.choice_context = "Myriad Excesses Correct"
            self.name_player_making_choices = primary_player.name_player
            self.resolving_search_box = True
        else:
            self.delete_reaction()
