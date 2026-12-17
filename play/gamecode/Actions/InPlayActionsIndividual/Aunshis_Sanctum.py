async def aunshis_sanctum(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if primary_player.check_if_trait_at_planet(planet_pos, "Ethereal"):
        primary_player.ready_given_pos(planet_pos, unit_pos)
        self.action_cleanup()
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "No Ethereal unit present at that planet.")
