async def omnissiahs_blessing(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if primary_player.get_number() == game_update_string[1]:
        if primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Vehicle") or \
                primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Tech-Priest"):
            if primary_player.get_has_faith_given_pos(planet_pos, unit_pos):
                if not primary_player.get_ready_given_pos(planet_pos, unit_pos):
                    primary_player.ready_given_pos(planet_pos, unit_pos)
                    primary_player.increase_faith_given_pos(planet_pos, unit_pos, 1)
                    primary_player.resolve_played_any_event()
                    self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card does not have Faith.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not a Tech-Priest or Vehicle unit.")
