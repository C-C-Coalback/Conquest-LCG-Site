async def shroud_cruiser(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if self.action_object.chosen_first_card:
        og_pla, og_pos = self.action_object.misc_target_unit
        if abs(chosen_planet - og_pla) == 1:
            primary_player.reset_aiming_reticle_in_play(og_pla, og_pos)
            primary_player.move_unit_to_planet(og_pla, og_pos, chosen_planet)
            self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Shroud Cruiser only moves to adjacent planets.")
