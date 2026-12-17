async def keep_firing(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.number:
        if primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Tank"):
            if not primary_player.get_ready_given_pos(planet_pos, unit_pos):
                primary_player.ready_given_pos(planet_pos, unit_pos)
                primary_player.resolve_played_any_event()
                self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not a Tank unit.")
