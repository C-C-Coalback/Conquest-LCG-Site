async def holy_chapel(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if player_owning_card.get_faction_given_pos(planet_pos, unit_pos) == "Astra Militarum" or \
            player_owning_card.get_faction_given_pos(planet_pos, unit_pos) == "Space Marines":
        if player_owning_card.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
            player_owning_card.increase_faith_given_pos(planet_pos, unit_pos, 1)
            self.action_object.misc_counter = self.action_object.misc_counter - 1
            if self.action_object.misc_counter < 1:
                self.action_cleanup()
                await self.send_update_message("Completed Holy Chapel")
            else:
                await self.send_update_message(str(self.action_object.misc_counter) + " targets left for Holy Chapel")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not an army unit.")
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Card is not a Space Marines or Astra Militarum unit.")
