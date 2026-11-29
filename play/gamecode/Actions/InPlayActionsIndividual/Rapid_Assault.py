async def rapid_assault(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if self.action_object.chosen_second_card:
        if self.action_object.misc_target_planet == planet_pos:
            if game_update_string[1] == primary_player.number:
                if primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Kabalite"):
                    primary_player.ready_given_pos(planet_pos, unit_pos)
                    self.action_object.misc_counter += 1
                    if self.action_object.misc_counter > 1:
                        await primary_player.dark_eldar_event_played()
                        primary_player.resolve_played_any_event()
                        self.action_cleanup()
                    else:
                        await self.send_update_message(str(self.action_object.misc_counter) + " uses left of Rapid Assault")
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Card is not a Kabalite unit.")
