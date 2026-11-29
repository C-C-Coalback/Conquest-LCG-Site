async def rapid_evolution_termagant(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    primary_player.summon_token_at_planet("Termagant", chosen_planet)
    self.action_object.action_chosen = "Rapid Evolution"
    await self.send_update_message("You many now continue with Rapid Evolution")
