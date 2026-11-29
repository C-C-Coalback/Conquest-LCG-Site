async def evangelizing_ships(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if not self.action_object.chosen_first_card:
        if game_update_string[1] == primary_player.get_number():
            if primary_player.spend_faith_given_pos(planet_pos, unit_pos, 1):
                await self.send_update_message("Faith paid, please continue.")
                self.action_object.chosen_first_card = True
                self.action_object.chosen_second_card = False
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "No Faith on that unit.")
