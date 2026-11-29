async def unending_barrage(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if primary_player.get_number() == game_update_string[1]:
        if not self.action_object.chosen_first_card:
            if primary_player.get_ready_given_pos(planet_pos, unit_pos):
                if primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Artillery"):
                    primary_player.exhaust_given_pos(planet_pos, unit_pos)
                    self.action_object.misc_counter += 1
                    await self.send_update_message("Total artillery: " + str(self.action_object.misc_counter))
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Card is not an Artillery card.")
