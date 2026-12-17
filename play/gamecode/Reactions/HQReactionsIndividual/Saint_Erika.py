async def saint_erika(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction):
    if game_update_string[1] == primary_player.get_number():
        if primary_player.spend_faith_given_pos(planet_pos, unit_pos, 1):
            reaction.chosen_first_card = True
            await self.send_update_message("Select card in discard to bring back.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "No faith to spend on that unit.")
