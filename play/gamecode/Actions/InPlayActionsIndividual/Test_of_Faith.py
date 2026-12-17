async def test_of_faith(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.number:
        unique_found = False
        for i in range(primary_player.count_units_at_planet(planet_pos)):
            if primary_player.get_unique_given_pos(planet_pos, i):
                unique_found = True
        if unique_found:
            if primary_player.get_ability_given_pos(planet_pos, unit_pos) == "Cultist":
                if primary_player.sacrifice_card_in_play(planet_pos, unit_pos):
                    for i in range(primary_player.count_units_at_planet(planet_pos)):
                        if primary_player.check_for_trait_given_pos(planet_pos, i, "Cultist") or\
                                primary_player.check_for_trait_given_pos(planet_pos, i, "Ritualist"):
                            primary_player.increase_faith_given_pos(planet_pos, i, 2)
                    primary_player.drammask_nane_check()
                    primary_player.resolve_played_any_event()
                    self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not an army unit.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "No unique unit found at this planet.")
