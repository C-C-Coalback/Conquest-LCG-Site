async def troop_transport(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    primary_player.summon_token_at_planet("Guardsman", chosen_planet)
    if self.get_green_icon(chosen_planet):
        primary_player.summon_token_at_planet("Guardsman", chosen_planet)
    self.action_cleanup()
