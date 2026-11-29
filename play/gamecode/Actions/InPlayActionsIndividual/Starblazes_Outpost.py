async def starblazes_outpost(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.get_number():
        if not self.action_object.chosen_first_card:
            if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                if primary_player.check_if_faction_given_pos(planet_pos, unit_pos, "Astra Militarum"):
                    cost = primary_player.get_card_given_pos(planet_pos, unit_pos).get_cost()
                    primary_player.return_card_to_hand(planet_pos, unit_pos)
                    self.action_object.chosen_first_card = True
                    self.action_object.misc_counter = cost
                    self.action_object.misc_target_planet = planet_pos
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Card is not an Astra Militarum unit.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not an army unit.")
