async def imperial_blockade(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    self.imperial_blockades_active[chosen_planet] = self.imperial_blockades_active[chosen_planet] + 1
    planet_name = self.get_planet_name(chosen_planet)
    await self.send_update_message(planet_name + " targeted for Imperial Blockade.")
    primary_player.resolve_played_any_event()
    self.action_cleanup()
