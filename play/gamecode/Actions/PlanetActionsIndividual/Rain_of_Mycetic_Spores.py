async def rain_of_mycetic_spores(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if abs(self.action_object.misc_target_planet - chosen_planet) == 1:
        if not self.infested_planets[chosen_planet]:
            self.infest_planet(chosen_planet, primary_player)
            self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Planet is already infested.")
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Adjacent planet only.")
