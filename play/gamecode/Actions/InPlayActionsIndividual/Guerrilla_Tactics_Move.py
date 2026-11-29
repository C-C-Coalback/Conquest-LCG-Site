async def guerrilla_tactics_move(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.number:
        if planet_pos == self.action_object.misc_target_planet:
            if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                if primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Kroot"):
                    if planet_pos != self.round_number:
                        primary_player.move_unit_to_planet(planet_pos, unit_pos, self.round_number)
                    primary_player.resolve_played_any_event()
                    self.action_cleanup()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Card is not a Kroot unit.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not an army unit.")
