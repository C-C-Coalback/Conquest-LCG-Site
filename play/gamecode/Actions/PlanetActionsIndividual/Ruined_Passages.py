async def ruined_passages(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    for i in range(primary_player.count_units_at_planet(chosen_planet)):
        if primary_player.check_for_trait_given_pos(chosen_planet, i, "Genestealer"):
            primary_player.ready_given_pos(chosen_planet, i)
    self.action_cleanup()
