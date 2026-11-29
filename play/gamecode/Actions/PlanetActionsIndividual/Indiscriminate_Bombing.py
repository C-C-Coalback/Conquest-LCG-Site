async def indiscriminate_bombing(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if not self.action_object.chosen_first_card:
        self.action_object.chosen_first_card = True
        planet_name = self.planet_array[chosen_planet]
        self.action_object.misc_target_planet = chosen_planet
        await self.send_update_message(planet_name + " targeted for Indiscriminate Bombing.")
