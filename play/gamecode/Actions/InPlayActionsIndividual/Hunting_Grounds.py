async def hunting_grounds(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.number:
        if not self.action_object.chosen_first_card:
            if primary_player.get_name_given_pos(planet_pos, unit_pos) == "Khymera":
                if primary_player.sacrifice_card_in_play(planet_pos, unit_pos):
                    self.action_object.chosen_first_card = True
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not a Khymera.")
        else:
            if primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Creature"):
                if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                    if not primary_player.get_ready_given_pos(planet_pos, unit_pos):
                        primary_player.ready_given_pos(planet_pos, unit_pos)
                        self.action_cleanup()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Card is not an army unit.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not a Creature unit.")
