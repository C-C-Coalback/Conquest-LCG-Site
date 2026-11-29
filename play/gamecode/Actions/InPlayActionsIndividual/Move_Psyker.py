async def move_psyker(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if not self.action_object.chosen_first_card:
        if primary_player.number == game_update_string[1]:
            if primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Psyker"):
                if primary_player.get_ready_given_pos(planet_pos, unit_pos):
                    primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
                    primary_player.exhaust_given_pos(planet_pos, unit_pos)
                    self.action_object.misc_target_unit = (planet_pos, unit_pos)
                    self.action_object.chosen_first_card = True
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Card is not ready.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not a Psyker unit.")
