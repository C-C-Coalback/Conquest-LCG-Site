async def piercing_wail(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == "1":
        player_being_hit = self.p1
    else:
        player_being_hit = self.p2
    if player_being_hit.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
        if player_being_hit.get_cost_given_pos(planet_pos, unit_pos) <= self.action_object.misc_counter:
            can_continue = True
            if player_being_hit.name_player == secondary_player.name_player:
                if secondary_player.get_immune_to_enemy_events(planet_pos, unit_pos):
                    can_continue = False
            if can_continue:
                player_being_hit.exhaust_given_pos(planet_pos, unit_pos, card_effect=True)
                if not self.action_object.chosen_first_card:
                    self.action_object.chosen_first_card = True
                else:
                    primary_player.resolve_played_any_event()
                    self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Cost of the card is too great.")
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Card is not an army unit.")
