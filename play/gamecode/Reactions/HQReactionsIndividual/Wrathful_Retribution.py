async def wrathful_retribution(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction):
    if player_owning_card.get_has_faith_given_pos(planet_pos, unit_pos) > 0:
        if not player_owning_card.check_for_trait_given_pos(planet_pos, unit_pos, "Elite"):
            player_owning_card.ready_given_pos(planet_pos, unit_pos)
            self.delete_reaction()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              current_reaction + " cannot target Elite units.")
