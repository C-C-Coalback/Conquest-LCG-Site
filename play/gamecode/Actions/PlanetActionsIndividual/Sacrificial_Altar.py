async def sacrificial_altar(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if chosen_planet != self.round_number:
        secondary_player.sac_altar_rewards[chosen_planet] += 1
        primary_player.draw_card()
        primary_player.add_resources(1)
        self.action_cleanup()
        planet_name = self.get_planet_name(chosen_planet)
        await self.send_update_message(planet_name + " was targeted for Sacrificial Altar.")
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Sacrifical Altar must target a non-first planet.")
