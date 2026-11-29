async def da_workship(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    num_snotlings = len(secondary_player.victory_display)
    for _ in range(num_snotlings):
        primary_player.summon_token_at_planet("Snotlings", chosen_planet)
    self.action_cleanup()
