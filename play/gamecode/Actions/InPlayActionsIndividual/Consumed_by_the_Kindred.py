async def consumed_by_the_kindred(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.get_number():
        if not self.action_object.chosen_first_card:
            if primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Kroot"):
                if primary_player.get_ready_given_pos(planet_pos, unit_pos):
                    primary_player.exhaust_given_pos(planet_pos, unit_pos)
                    self.action_object.chosen_first_card = True
                    self.action_object.misc_target_unit = (planet_pos, unit_pos)
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Card is not ready.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not a Kroot unit.")
        else:
            if not primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Vehicle"):
                if (planet_pos, unit_pos) != self.action_object.misc_target_unit:
                    cost = primary_player.get_cost_given_pos(planet_pos, unit_pos)
                    if primary_player.sacrifice_card_in_play(planet_pos, unit_pos):
                        primary_player.add_resources(cost)
                        primary_player.resolve_played_any_event()
                        self.action_cleanup()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Cannot exhaust and sacrifice the same card.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is a Vehicle unit.")
