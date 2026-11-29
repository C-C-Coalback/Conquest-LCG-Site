async def consumption(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if planet_pos in self.action_object.misc_list:
        if game_update_string[1] == primary_player.get_number():
            if primary_player.sacrifice_card_in_play(planet_pos, unit_pos):
                self.action_object.misc_list.remove(planet_pos)
                if not self.action_object.misc_list:
                    self.action_object.player_with_action = secondary_player.name_player
                    if self.action_object.chosen_first_card:
                        self.action_cleanup()
                    else:
                        self.action_object.misc_list = []
                        for i in range(len(self.planets_in_play)):
                            if self.planets_in_play_array[i]:
                                self.action_object.misc_list.append(i)
                        self.action_object.chosen_first_card = True
                        await self.send_update_message(secondary_player.name_player + " performs Consumption sacrifices.")
