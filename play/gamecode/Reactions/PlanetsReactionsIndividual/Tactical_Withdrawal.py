async def tactical_withdrawal(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if not reaction.chosen_first_card:
        if abs(planet_pos - chosen_planet) == 1:
            reaction.misc_target_planet = chosen_planet
            reaction.chosen_first_card = True
            planet_name = self.planet_array[chosen_planet]
            await self.send_update_message("You may now move units to " + planet_name + ".")
