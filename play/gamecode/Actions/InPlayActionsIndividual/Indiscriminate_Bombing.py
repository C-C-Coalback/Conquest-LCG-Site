async def indiscriminate_bombing(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if self.action_object.chosen_first_card:
        if game_update_string[1] == primary_player.get_number():
            if self.action_object.misc_target_planet == planet_pos:
                if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                    primary_player.move_unit_at_planet_to_hq(planet_pos, unit_pos)
                    if not self.action_object.chosen_second_card:
                        self.action_object.player_with_action = secondary_player.name_player
                        self.action_object.chosen_second_card = True
                    else:
                        secondary_player.resolve_played_any_event()
                        self.action_cleanup()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Card is not an army unit.")
