async def spore_burst(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if self.action_object.chosen_first_card:
        if self.infested_planets[chosen_planet]:
            card = self.preloaded_find_card(primary_player.discard[primary_player.aiming_reticle_coords_discard])
            primary_player.add_card_to_planet(card, chosen_planet)
            del primary_player.discard[primary_player.aiming_reticle_coords_discard]
            primary_player.aiming_reticle_coords_discard = None
            primary_player.resolve_played_any_event()
            self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Planet is not infested.")
