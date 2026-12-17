async def predation(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    adj_1 = chosen_planet - 1
    adj_2 = chosen_planet + 1
    adj_1_infested = False
    adj_2_infested = False
    if -1 < adj_1 < 7:
        if self.infested_planets[adj_1]:
            adj_1_infested = True
    if -1 < adj_2 < 7:
        if self.infested_planets[adj_2]:
            adj_2_infested = True
    if adj_1_infested or adj_2_infested:
        self.infest_planet(chosen_planet, primary_player)
        primary_player.resolve_played_any_event()
        self.action_cleanup()
        primary_player.aiming_reticle_coords_hand = None
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Planet is not adjacent to an infested planet.")
