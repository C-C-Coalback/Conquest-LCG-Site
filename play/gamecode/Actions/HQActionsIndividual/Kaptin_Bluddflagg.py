async def kaptin_bluddflagg(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if not self.action_object.chosen_first_card:
        if game_update_string[1] == primary_player.get_number():
            if primary_player.check_is_unit_at_pos(planet_pos, unit_pos):
                if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                    if not primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Elite"):
                        self.action_object.chosen_first_card = True
                        self.action_object.misc_target_unit = (planet_pos, unit_pos)
                        primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
                    else:
                        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                          "Card is an Elite unit.")
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Card is not an army unit.")
