async def nesting_chamber(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if not self.infested_planets[chosen_planet]:
        num_genestealers = 0
        for i in range(primary_player.count_units_at_planet(chosen_planet)):
            if primary_player.check_for_trait_given_pos(chosen_planet, i, "Genestealer"):
                num_genestealers += 1
        if num_genestealers > 1:
            self.infest_planet(chosen_planet, primary_player)
        self.action_cleanup()
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Planet is already infested.")
