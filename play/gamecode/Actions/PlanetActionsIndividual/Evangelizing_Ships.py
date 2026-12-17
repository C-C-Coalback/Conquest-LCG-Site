async def evangelizing_ships(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if not self.action_object.chosen_second_card:
        if self.action_object.chosen_first_card:
            if not self.get_green_icon(chosen_planet):
                primary_player.summon_token_at_planet("Guardsman", chosen_planet)
                self.action_object.chosen_second_card = True
                self.action_object.player_with_action = secondary_player.name_player
                await self.send_update_message(secondary_player.name_player +
                                               " must move the Evangelizing Ships to a planet.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Evangelizing Ships only puts units into play at non-strongpoint (green) planets.")
    else:
        og_pla, og_pos = self.action_object.position_of_actioned_card
        if chosen_planet != og_pla:
            secondary_player.reset_aiming_reticle_in_play(og_pla, og_pos)
            secondary_player.move_unit_to_planet(og_pla, og_pos, chosen_planet)
            self.action_cleanup()
