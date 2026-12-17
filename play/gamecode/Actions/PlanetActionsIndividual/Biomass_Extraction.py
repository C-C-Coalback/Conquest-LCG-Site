async def biomass_extraction(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if self.infested_planets[chosen_planet]:
        self.infested_planets[chosen_planet] = False
        primary_player.add_resources(1)
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Planet is not infested.")
